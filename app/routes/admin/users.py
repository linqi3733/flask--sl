from flask import render_template, request, redirect, url_for, flash, session, jsonify
from app.routes.admin import admin
from app.models import db, User, RecognitionRecord, Post
from datetime import datetime


def admin_required_check():
    """检查管理员权限"""
    if not session.get('admin_id'):
        return redirect(url_for('admin.login'))
    return None


@admin.route('/users')
def users():
    """用户管理列表"""
    check = admin_required_check()
    if check:
        return check

    page = request.args.get('page', 1, type=int)
    status = request.args.get('status', '')
    search = request.args.get('search', '')

    query = User.query

    if status:
        query = query.filter_by(status=status)
    if search:
        query = query.filter(
            (User.username.like(f'%{search}%')) |
            (User.email.like(f'%{search}%'))
        )

    pagination = query.order_by(User.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False
    )

    users = pagination.items

    return render_template('admin/users.html',
                           users=users,
                           pagination=pagination,
                           current_status=status,
                           search=search)


@admin.route('/user/<int:id>')
def user_detail(id):
    """用户详情"""
    check = admin_required_check()
    if check:
        return check

    user = User.query.get_or_404(id)

    # 用户统计
    user_stats = {
        'recognitions': RecognitionRecord.query.filter_by(user_id=id).count(),
        'posts': Post.query.filter_by(user_id=id).count(),
        'comments': user.comments.count(),
    }

    # 最近识别记录
    recent_recognitions = RecognitionRecord.query.filter_by(user_id=id).order_by(
        RecognitionRecord.created_at.desc()
    ).limit(10).all()

    return render_template('admin/user_detail.html',
                           user=user,
                           user_stats=user_stats,
                           recent_recognitions=recent_recognitions)


@admin.route('/user/<int:id>/status', methods=['POST'])
def update_user_status(id):
    """更新用户状态"""
    check = admin_required_check()
    if check:
        return check

    user = User.query.get_or_404(id)
    status = request.form.get('status')

    if status in ['active', 'banned', 'inactive']:
        user.status = status
        db.session.commit()

        # 记录操作日志
        from app.models import OperationLog
        log = OperationLog(
            admin_id=session.get('admin_id'),
            action='update',
            target='user',
            target_id=id,
            details={'field': 'status', 'value': status}
        )
        db.session.add(log)
        db.session.commit()

        flash(f'用户状态已更新为: {status}', 'success')
    else:
        flash('无效的状态值', 'danger')

    return redirect(url_for('admin.user_detail', id=id))
