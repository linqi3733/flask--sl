from flask import Blueprint
from functools import wraps
from flask_login import current_user
from flask import abort

# 创建管理后台蓝图
admin = Blueprint('admin', __name__)

# 导入所有路由模块
from app.routes.admin import auth, dashboard, users, content, logs


def admin_required(f):
    """管理员权限装饰器"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            abort(403)
        if current_user.role not in ['admin', 'super_admin']:
            abort(403)
        return f(*args, **kwargs)
    return decorated_function
