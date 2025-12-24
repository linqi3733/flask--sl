import os
from flask import Flask
from flask_migrate import Migrate
from app.config import config
from app.models import db, login_manager


migrate = Migrate()


def create_app(config_name='default'):
    """应用工厂函数"""
    app = Flask(__name__)

    # 加载配置
    app.config.from_object(config[config_name])

    # 初始化扩展
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # 配置登录管理器
    login_manager.login_view = 'auth.login'
    login_manager.login_message = '请先登录'
    login_manager.login_message_category = 'info'

    # 确保上传目录存在
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(os.path.join(app.config['UPLOAD_FOLDER'], 'avatars'), exist_ok=True)
    os.makedirs(os.path.join(app.config['UPLOAD_FOLDER'], 'recognition'), exist_ok=True)
    os.makedirs(os.path.join(app.config['UPLOAD_FOLDER'], 'tutorials'), exist_ok=True)

    # 注册蓝图
    from app.routes import main, auth, recognition, learning, community
    from app.routes.admin import admin as admin_blueprint

    app.register_blueprint(main.bp)
    app.register_blueprint(auth.bp, url_prefix='/auth')
    app.register_blueprint(recognition.bp, url_prefix='/recognition')
    app.register_blueprint(learning.bp, url_prefix='/learning')
    app.register_blueprint(community.bp, url_prefix='/community')
    app.register_blueprint(admin_blueprint, url_prefix='/admin')

    # 注册全局错误处理器
    register_error_handlers(app)

    # 注册上下文处理器
    register_context_processors(app)

    return app


def register_error_handlers(app):
    """注册错误处理器"""
    from flask import render_template

    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('errors/500.html'), 500

    @app.errorhandler(403)
    def forbidden_error(error):
        return render_template('errors/403.html'), 403


def register_context_processors(app):
    """注册上下文处理器"""
    from datetime import datetime

    @app.context_processor
    def utility_processor():
        return {
            'now': datetime.utcnow(),
        }
