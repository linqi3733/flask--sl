from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from datetime import datetime
from app.models import db, Post, Comment

bp = Blueprint('community', __name__)


@bp.route('/')
def index():
    """社区首页"""
    page = request.args.get('page', 1, type=int)
    category = request.args.get('category', '')
    sort = request.args.get('sort', 'latest')  # latest, popular

    query = Post.query.filter_by(status='published')

    if category:
        query = query.filter_by(category=category)

    # 排序
    if sort == 'popular':
        query = query.order_by(Post.likes.desc(), Post.views.desc())
    else:
        query = query.order_by(Post.is_pinned.desc(), Post.created_at.desc())

    pagination = query.paginate(
        page=page, per_page=current_app.config['POSTS_PER_PAGE'], error_out=False
    )

    posts = pagination.items

    # 获取分类列表
    categories = Post.query.with_entities(Post.category).distinct().all()
    categories = [c[0] for c in categories if c[0]]

    return render_template('community/posts.html',
                           posts=posts,
                           pagination=pagination,
                           categories=categories,
                           current_category=category,
                           current_sort=sort)


@bp.route('/post/<int:id>')
def post_detail(id):
    """帖子详情"""
    post = Post.query.get_or_404(id)

    # 增加浏览量
    post.views += 1
    db.session.commit()

    # 获取评论
    comments = Comment.query.filter_by(post_id=id, parent_id=None, status='published').order_by(
        Comment.created_at.desc()
    ).all()

    return render_template('community/detail.html', post=post, comments=comments)


@bp.route('/post/create', methods=['GET', 'POST'])
@login_required
def create_post():
    """发布帖子"""
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        category = request.form.get('category', '交流')

        if not title or not content:
            flash('标题和内容不能为空', 'danger')
            return redirect(url_for('community.create_post'))

        post = Post(
            user_id=current_user.id,
            title=title,
            content=content,
            category=category
        )
        db.session.add(post)

        # 更新用户统计
        current_user.post_count += 1
        db.session.commit()

        flash('发布成功！', 'success')
        return redirect(url_for('community.post_detail', id=post.id))

    return render_template('community/create.html')


@bp.route('/post/<int:id>/comment', methods=['POST'])
@login_required
def add_comment(id):
    """添加评论"""
    post = Post.query.get_or_404(id)
    content = request.form.get('content')
    parent_id = request.form.get('parent_id', type=int)

    if not content:
        flash('评论内容不能为空', 'danger')
        return redirect(url_for('community.post_detail', id=id))

    comment = Comment(
        post_id=id,
        user_id=current_user.id,
        content=content,
        parent_id=parent_id
    )
    db.session.add(comment)

    # 更新帖子评论数
    post.comment_count += 1
    db.session.commit()

    flash('评论成功！', 'success')
    return redirect(url_for('community.post_detail', id=id))
