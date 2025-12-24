from flask import render_template, redirect, url_for, flash, request, session
from datetime import datetime
from app.routes.admin import admin
from app.models import db, Admin

@admin.route('/login', methods=['GET', 'POST'])
def login():
    """管理员登录"""
    if session.get('admin_id'):
        return redirect(url_for('admin.dashboard'))

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        admin_user = Admin.query.filter_by(username=username).first()

        if admin_user and admin_user.check_password(password):
            if admin_user.status == 'inactive':
                flash('账号已被禁用', 'danger')
                return redirect(url_for('admin.login'))

            session['admin_id'] = admin_user.id
            session['admin_username'] = admin_user.username
            session['admin_role'] = admin_user.role

            admin_user.last_login = datetime.utcnow()
            db.session.commit()

            flash('登录成功！', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('用户名或密码错误', 'danger')

    return render_template('admin/login.html')


@admin.route('/logout')
def logout():
    """管理员登出"""
    session.clear()
    flash('已退出登录', 'info')
    return redirect(url_for('admin.login'))
