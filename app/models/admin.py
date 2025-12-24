from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from app.models import db


class Admin(db.Model):
    """管理员模型"""
    __tablename__ = 'admins'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)

    # 权限和角色
    role = db.Column(db.String(20), default='admin')  # admin, super_admin
    permissions = db.Column(db.JSON, default=dict)  # 权限列表

    # 个人信息
    email = db.Column(db.String(120), unique=True)
    real_name = db.Column(db.String(64))

    # 状态
    status = db.Column(db.String(20), default='active')  # active, inactive

    # 时间戳
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)

    # 关系
    operation_logs = db.relationship('OperationLog', backref='admin', lazy='dynamic')

    def set_password(self, password):
        """设置密码"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """验证密码"""
        return check_password_hash(self.password_hash, password)

    def has_permission(self, permission):
        """检查权限"""
        if self.role == 'super_admin':
            return True
        return self.permissions.get(permission, False)

    def __repr__(self):
        return f'<Admin {self.username}>'
