from flask import render_template, session, redirect, url_for
from app.routes.admin import admin
from app.models import db, User, RecognitionRecord, Post, Tutorial, LoginLog
from sqlalchemy import func
from datetime import datetime, timedelta


def admin_required_check():
    """检查管理员权限"""
    if not session.get('admin_id'):
        return redirect(url_for('admin.login'))
    return None


@admin.route('/')
@admin.route('/dashboard')
def dashboard():
    """管理后台首页"""
    check = admin_required_check()
    if check:
        return check

    # 统计数据
    stats = {
        'total_users': User.query.count(),
        'active_users': User.query.filter_by(status='active').count(),
        'total_posts': Post.query.count(),
        'total_recognitions': RecognitionRecord.query.count(),
    }

    # 今日数据
    today = datetime.utcnow().date()
    today_stats = {
        'new_users': User.query.filter(func.date(User.created_at) == today).count(),
        'new_posts': Post.query.filter(func.date(Post.created_at) == today).count(),
        'recognitions': RecognitionRecord.query.filter(func.date(RecognitionRecord.created_at) == today).count(),
    }

    # 最近7天的登录趋势
    seven_days_ago = datetime.utcnow() - timedelta(days=7)
    login_trend = db.session.query(
        func.date(LoginLog.login_time).label('date'),
        func.count(LoginLog.id).label('count')
    ).filter(
        LoginLog.login_time >= seven_days_ago,
        LoginLog.status == 'success'
    ).group_by(
        func.date(LoginLog.login_time)
    ).all()

    # 最新用户
    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()

    # 最新帖子
    recent_posts = Post.query.order_by(Post.created_at.desc()).limit(5).all()

    return render_template('admin/dashboard.html',
                           stats=stats,
                           today_stats=today_stats,
                           login_trend=login_trend,
                           recent_users=recent_users,
                           recent_posts=recent_posts)
