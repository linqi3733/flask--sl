from flask import render_template, request, redirect, url_for, flash, session
from app.routes.admin import admin
from app.models import db, Tutorial, SignWord, Post
from datetime import datetime


def admin_required_check():
    """检查管理员权限"""
    if not session.get('admin_id'):
        return redirect(url_for('admin.login'))
    return None


@admin.route('/tutorials')
def tutorials():
    """教程管理"""
    check = admin_required_check()
    if check:
        return check

    page = request.args.get('page', 1, type=int)
    status = request.args.get('status', '')

    query = Tutorial.query

    if status:
        query = query.filter_by(status=status)

    pagination = query.order_by(Tutorial.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False
    )

    tutorials = pagination.items

    return render_template('admin/tutorials.html',
                           tutorials=tutorials,
                           pagination=pagination,
                           current_status=status)


@admin.route('/tutorial/<int:id>/delete', methods=['POST'])
def delete_tutorial(id):
    """删除教程"""
    check = admin_required_check()
    if check:
        return check

    tutorial = Tutorial.query.get_or_404(id)
    db.session.delete(tutorial)

    # 记录操作日志
    from app.models import OperationLog
    log = OperationLog(
        admin_id=session.get('admin_id'),
        action='delete',
        target='tutorial',
        target_id=id,
        details={'title': tutorial.title}
    )
    db.session.add(log)
    db.session.commit()

    flash('教程已删除', 'success')
    return redirect(url_for('admin.tutorials'))


@admin.route('/posts')
def posts():
    """帖子管理"""
    check = admin_required_check()
    if check:
        return check

    page = request.args.get('page', 1, type=int)
    status = request.args.get('status', '')

    query = Post.query

    if status:
        query = query.filter_by(status=status)

    pagination = query.order_by(Post.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False
    )

    posts = pagination.items

    return render_template('admin/posts.html',
                           posts=posts,
                           pagination=pagination,
                           current_status=status)


@admin.route('/post/<int:id>/status', methods=['POST'])
def update_post_status(id):
    """更新帖子状态"""
    check = admin_required_check()
    if check:
        return check

    post = Post.query.get_or_404(id)
    status = request.form.get('status')

    if status in ['published', 'hidden', 'deleted']:
        post.status = status
        db.session.commit()

        # 记录操作日志
        from app.models import OperationLog
        log = OperationLog(
            admin_id=session.get('admin_id'),
            action='update',
            target='post',
            target_id=id,
            details={'field': 'status', 'value': status}
        )
        db.session.add(log)
        db.session.commit()

        flash(f'帖子状态已更新', 'success')
    else:
        flash('无效的状态值', 'danger')

    return redirect(url_for('admin.posts'))


@admin.route('/dictionary')
def dictionary():
    """词典管理"""
    check = admin_required_check()
    if check:
        return check

    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')

    query = SignWord.query

    if search:
        query = query.filter(SignWord.word.like(f'%{search}%'))

    pagination = query.order_by(SignWord.word.asc()).paginate(
        page=page, per_page=30, error_out=False
    )

    words = pagination.items

    return render_template('admin/dictionary.html',
                           words=words,
                           pagination=pagination,
                           search=search)
