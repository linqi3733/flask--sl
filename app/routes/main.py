from flask import Blueprint, render_template, current_app
from flask_login import current_user
from app.models import db, User, RecognitionRecord, Post, Tutorial
from sqlalchemy import func

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    """首页"""
    # 获取统计数据
    stats = {
        'total_users': User.query.count(),
        'total_recognitions': RecognitionRecord.query.count(),
        'total_posts': Post.query.filter_by(status='published').count(),
        'total_tutorials': Tutorial.query.filter_by(status='published').count(),
    }

    # 获取热门教程
    hot_tutorials = Tutorial.query.filter_by(status='published').order_by(
        Tutorial.views.desc()
    ).limit(6).all()

    # 获取最新社区动态
    recent_posts = Post.query.filter_by(status='published').order_by(
        Post.created_at.desc()
    ).limit(5).all()

    return render_template('main/index.html',
                           stats=stats,
                           hot_tutorials=hot_tutorials,
                           recent_posts=recent_posts)


@bp.route('/about')
def about():
    """关于页面"""
    return render_template('main/about.html')
