from datetime import datetime
from app.models import db


class RecognitionRecord(db.Model):
    """识别记录模型"""
    __tablename__ = 'recognition_records'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)

    # 识别信息
    image_path = db.Column(db.String(256), nullable=False)
    recognition_type = db.Column(db.String(20), default='image')  # image, camera
    result = db.Column(db.String(128))  # 识别结果
    confidence = db.Column(db.Float)  # 置信度

    # 详细结果（JSON格式存储多个可能的结果）
    detailed_results = db.Column(db.JSON)

    # 处理信息
    processing_time = db.Column(db.Float)  # 处理时间（秒）
    status = db.Column(db.String(20), default='success')  # success, failed
    error_message = db.Column(db.Text)

    # 时间戳
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'result': self.result,
            'confidence': self.confidence,
            'detailed_results': self.detailed_results,
            'processing_time': self.processing_time,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }

    def __repr__(self):
        return f'<RecognitionRecord {self.id}: {self.result}>'
