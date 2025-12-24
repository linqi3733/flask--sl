from flask import Blueprint, render_template, request, current_app
from app.models import Tutorial, SignWord

bp = Blueprint('learning', __name__)


@bp.route('/tutorials')
def tutorials():
    """教程列表"""
    page = request.args.get('page', 1, type=int)
    category = request.args.get('category', '')
    difficulty = request.args.get('difficulty', '')

    query = Tutorial.query.filter_by(status='published')

    if category:
        query = query.filter_by(category=category)
    if difficulty:
        query = query.filter_by(difficulty=difficulty)

    pagination = query.order_by(Tutorial.order.asc(), Tutorial.created_at.desc()).paginate(
        page=page, per_page=current_app.config['POSTS_PER_PAGE'], error_out=False
    )

    tutorials = pagination.items

    # 获取分类列表
    categories = Tutorial.query.with_entities(Tutorial.category).distinct().all()
    categories = [c[0] for c in categories if c[0]]

    return render_template('learning/tutorials.html',
                           tutorials=tutorials,
                           pagination=pagination,
                           categories=categories,
                           current_category=category,
                           current_difficulty=difficulty)


@bp.route('/tutorial/<int:id>')
def tutorial_detail(id):
    """教程详情"""
    tutorial = Tutorial.query.get_or_404(id)

    # 增加浏览量
    tutorial.views += 1
    from app.models import db
    db.session.commit()

    return render_template('learning/tutorial_detail.html', tutorial=tutorial)


@bp.route('/dictionary')
def dictionary():
    """手语词典"""
    page = request.args.get('page', 1, type=int)
    category = request.args.get('category', '')
    search = request.args.get('search', '')

    query = SignWord.query

    if category:
        query = query.filter_by(category=category)
    if search:
        query = query.filter(SignWord.word.like(f'%{search}%'))

    pagination = query.order_by(SignWord.word.asc()).paginate(
        page=page, per_page=24, error_out=False
    )

    words = pagination.items

    # 获取分类列表
    categories = SignWord.query.with_entities(SignWord.category).distinct().all()
    categories = [c[0] for c in categories if c[0]]

    return render_template('learning/dictionary.html',
                           words=words,
                           pagination=pagination,
                           categories=categories,
                           current_category=category,
                           search=search)


@bp.route('/word/<int:id>')
def word_detail(id):
    """词汇详情"""
    word = SignWord.query.get_or_404(id)

    # 增加搜索计数
    word.search_count += 1
    from app.models import db
    db.session.commit()

    # 获取相关词汇
    related = []
    if word.related_words:
        related = SignWord.query.filter(SignWord.id.in_(word.related_words)).limit(6).all()

    return render_template('learning/word_detail.html', word=word, related=related)


@bp.route('/practice')
def practice():
    """练习测试"""
    return render_template('learning/practice.html')
