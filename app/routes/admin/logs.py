from flask import render_template, request, redirect, url_for, session
from app.routes.admin import admin
from app.models import LoginLog, OperationLog
from datetime import datetime, timedelta


def admin_required_check():
    """检查管理员权限"""
    if not session.get('admin_id'):
        return redirect(url_for('admin.login'))
    return None


@admin.route('/logs/login')
def login_logs():
    """登录日志"""
    check = admin_required_check()
    if check:
        return check

    page = request.args.get('page', 1, type=int)
    status = request.args.get('status', '')
    days = request.args.get('days', 7, type=int)

    query = LoginLog.query

    if status:
        query = query.filter_by(status=status)

    # 时间范围
    if days > 0:
        start_date = datetime.utcnow() - timedelta(days=days)
        query = query.filter(LoginLog.login_time >= start_date)

    pagination = query.order_by(LoginLog.login_time.desc()).paginate(
        page=page, per_page=50, error_out=False
    )

    logs = pagination.items

    return render_template('admin/login_logs.html',
                           logs=logs,
                           pagination=pagination,
                           current_status=status,
                           current_days=days)


@admin.route('/logs/operation')
def operation_logs():
    """操作日志"""
    check = admin_required_check()
    if check:
        return check

    page = request.args.get('page', 1, type=int)
    action = request.args.get('action', '')
    days = request.args.get('days', 7, type=int)

    query = OperationLog.query

    if action:
        query = query.filter_by(action=action)

    # 时间范围
    if days > 0:
        start_date = datetime.utcnow() - timedelta(days=days)
        query = query.filter(OperationLog.created_at >= start_date)

    pagination = query.order_by(OperationLog.created_at.desc()).paginate(
        page=page, per_page=50, error_out=False
    )

    logs = pagination.items

    return render_template('admin/operation_logs.html',
                           logs=logs,
                           pagination=pagination,
                           current_action=action,
                           current_days=days)
