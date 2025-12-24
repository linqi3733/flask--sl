from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.urls import url_parse
from datetime import datetime
from app.models import db, User, LoginLog

bp = Blueprint('auth', __name__)


@bp.route('/login', methods=['GET', 'POST'])
def login():
    """用户登录"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        remember = request.form.get('remember', False)

        user = User.query.filter(
            (User.username == username) | (User.email == username)
        ).first()

        # 记录登录日志
        log = LoginLog(
            user_id=user.id if user else None,
            ip_address=request.remote_addr,
            user_agent=request.headers.get('User-Agent', '')
        )

        if user and user.check_password(password):
            if user.status == 'banned':
                log.status = 'failed'
                log.failure_reason = 'account_banned'
                db.session.add(log)
                db.session.commit()
                flash('账号已被封禁', 'danger')
                return redirect(url_for('auth.login'))

            login_user(user, remember=remember)
            user.last_login = datetime.utcnow()
            user.login_count += 1

            log.status = 'success'
            db.session.add(log)
            db.session.commit()

            next_page = request.args.get('next')
            if not next_page or url_parse(next_page).netloc != '':
                next_page = url_for('main.index')

            flash('登录成功！', 'success')
            return redirect(next_page)
        else:
            log.status = 'failed'
            log.failure_reason = 'invalid_credentials'
            db.session.add(log)
            db.session.commit()
            flash('用户名或密码错误', 'danger')

    return render_template('auth/login.html')


@bp.route('/register', methods=['GET', 'POST'])
def register():
    """用户注册"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        # 验证
        if password != confirm_password:
            flash('两次密码不一致', 'danger')
            return redirect(url_for('auth.register'))

        if User.query.filter_by(username=username).first():
            flash('用户名已存在', 'danger')
            return redirect(url_for('auth.register'))

        if User.query.filter_by(email=email).first():
            flash('邮箱已被注册', 'danger')
            return redirect(url_for('auth.register'))

        # 创建用户
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        flash('注册成功！请登录', 'success')
        return redirect(url_for('auth.login'))

    return render_template('auth/register.html')


@bp.route('/logout')
@login_required
def logout():
    """用户登出"""
    logout_user()
    flash('已退出登录', 'info')
    return redirect(url_for('main.index'))


@bp.route('/profile')
@login_required
def profile():
    """个人中心"""
    # 获取用户的识别记录统计
    recognition_stats = {
        'total': current_user.recognition_records.count(),
        'recent': current_user.recognition_records.order_by(
            RecognitionRecord.created_at.desc()
        ).limit(10).all()
    }

    return render_template('auth/profile.html', recognition_stats=recognition_stats)
