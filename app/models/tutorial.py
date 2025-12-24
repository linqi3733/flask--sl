from datetime import datetime
from app.models import db


class Tutorial(db.Model):
    """教程模型"""
    __tablename__ = 'tutorials'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    content = db.Column(db.Text, nullable=False)

    # 分类和标签
    category = db.Column(db.String(64), index=True)  # 基础、进阶、高级
    tags = db.Column(db.JSON)  # 标签列表

    # 媒体资源
    image = db.Column(db.String(256))  # 封面图
    video_url = db.Column(db.String(512))  # 视频链接

    # 难度和顺序
    difficulty = db.Column(db.String(20), default='beginner')  # beginner, intermediate, advanced
    order = db.Column(db.Integer, default=0)  # 显示顺序

    # 统计数据
    views = db.Column(db.Integer, default=0)
    likes = db.Column(db.Integer, default=0)

    # 状态
    status = db.Column(db.String(20), default='published')  # draft, published

    # 作者信息
    author_id = db.Column(db.Integer)
    author_name = db.Column(db.String(64))

    # 时间戳
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<Tutorial {self.title}>'


class SignWord(db.Model):
    """手语词典模型"""
    __tablename__ = 'sign_words'

    id = db.Column(db.Integer, primary_key=True)
    word = db.Column(db.String(64), unique=True, nullable=False, index=True)
    pinyin = db.Column(db.String(128))  # 拼音

    # 描述
    description = db.Column(db.Text)
    usage_example = db.Column(db.Text)  # 使用示例

    # 媒体资源
    image_path = db.Column(db.String(256))  # 图片路径
    video_path = db.Column(db.String(256))  # 视频路径
    gif_path = db.Column(db.String(256))  # GIF路径

    # 分类
    category = db.Column(db.String(64), index=True)  # 日常、数字、字母等
    subcategory = db.Column(db.String(64))

    # 相关词汇
    related_words = db.Column(db.JSON)  # 相关词汇ID列表

    # 统计数据
    search_count = db.Column(db.Integer, default=0)
    practice_count = db.Column(db.Integer, default=0)

    # 时间戳
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<SignWord {self.word}>'
