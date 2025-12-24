from datetime import datetime
from app.models import db


class LoginLog(db.Model):
    """登录日志模型"""
    __tablename__ = 'login_logs'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), index=True)

    # 登录信息
    ip_address = db.Column(db.String(45))  # 支持IPv6
    user_agent = db.Column(db.String(256))

    # 登录状态
    status = db.Column(db.String(20))  # success, failed
    login_type = db.Column(db.String(20), default='password')  # password, oauth
    failure_reason = db.Column(db.String(128))  # 失败原因

    # 时间戳
    login_time = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    def __repr__(self):
        return f'<LoginLog {self.id}: {self.status}>'


class OperationLog(db.Model):
    """操作日志模型"""
    __tablename__ = 'operation_logs'

    id = db.Column(db.Integer, primary_key=True)
    admin_id = db.Column(db.Integer, db.ForeignKey('admins.id'), index=True)

    # 操作信息
    action = db.Column(db.String(64), nullable=False)  # create, update, delete
    target = db.Column(db.String(64))  # 操作对象类型
    target_id = db.Column(db.Integer)  # 操作对象ID

    # 详细信息
    details = db.Column(db.JSON)  # 操作详情

    # 请求信息
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(256))

    # 时间戳
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    def __repr__(self):
        return f'<OperationLog {self.action}: {self.target}>'
