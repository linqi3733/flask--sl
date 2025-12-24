from datetime import datetime
from app.models import db


class Post(db.Model):
    """社区帖子模型"""
    __tablename__ = 'posts'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)

    # 内容
    title = db.Column(db.String(128), nullable=False)
    content = db.Column(db.Text, nullable=False)
    images = db.Column(db.JSON)  # 图片列表

    # 分类和标签
    category = db.Column(db.String(64), index=True)
    tags = db.Column(db.JSON)

    # 状态
    status = db.Column(db.String(20), default='published')  # draft, published, hidden, deleted
    is_pinned = db.Column(db.Boolean, default=False)  # 是否置顶

    # 统计数据
    views = db.Column(db.Integer, default=0)
    likes = db.Column(db.Integer, default=0)
    comment_count = db.Column(db.Integer, default=0)

    # 时间戳
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 关系
    comments = db.relationship('Comment', backref='post', lazy='dynamic', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Post {self.title}>'


class Comment(db.Model):
    """评论模型"""
    __tablename__ = 'comments'

    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey('posts.id'), nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    # 内容
    content = db.Column(db.Text, nullable=False)

    # 回复
    parent_id = db.Column(db.Integer, db.ForeignKey('comments.id'))  # 父评论ID（用于回复）

    # 统计数据
    likes = db.Column(db.Integer, default=0)

    # 状态
    status = db.Column(db.String(20), default='published')  # published, hidden, deleted

    # 时间戳
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    # 关系
    replies = db.relationship('Comment', backref=db.backref('parent', remote_side=[id]), lazy='dynamic')

    def __repr__(self):
        return f'<Comment {self.id}>'
