from flask import Blueprint, render_template, request, jsonify, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
import os
from datetime import datetime
from app.models import db, RecognitionRecord
from app.services.recognition_service import RecognitionService

bp = Blueprint('recognition', __name__)

# 初始化识别服务
recognition_service = RecognitionService()


def allowed_file(filename):
    """检查文件类型"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']


@bp.route('/')
@login_required
def index():
    """识别首页"""
    return render_template('recognition/upload.html')


@bp.route('/upload', methods=['POST'])
@login_required
def upload():
    """上传图片识别"""
    if 'image' not in request.files:
        return jsonify({'success': False, 'message': '没有上传文件'}), 400

    file = request.files['image']

    if file.filename == '':
        return jsonify({'success': False, 'message': '文件名为空'}), 400

    if not allowed_file(file.filename):
        return jsonify({'success': False, 'message': '不支持的文件类型'}), 400

    try:
        # 保存文件
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        filename = f"{current_user.id}_{timestamp}_{filename}"
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], 'recognition', filename)
        file.save(filepath)

        # 识别
        start_time = datetime.now()
        result = recognition_service.recognize_image(filepath)
        processing_time = (datetime.now() - start_time).total_seconds()

        # 保存记录
        record = RecognitionRecord(
            user_id=current_user.id,
            image_path=f'uploads/recognition/{filename}',
            recognition_type='image',
            result=result['result'],
            confidence=result['confidence'],
            detailed_results=result.get('detailed_results'),
            processing_time=processing_time,
            status='success'
        )
        db.session.add(record)

        # 更新用户统计
        current_user.recognition_count += 1
        db.session.commit()

        return jsonify({
            'success': True,
            'result': result['result'],
            'confidence': result['confidence'],
            'detailed_results': result.get('detailed_results'),
            'processing_time': processing_time,
            'image_url': f'/static/uploads/recognition/{filename}'
        })

    except Exception as e:
        # 记录错误
        record = RecognitionRecord(
            user_id=current_user.id,
            image_path=f'uploads/recognition/{filename}' if 'filename' in locals() else '',
            recognition_type='image',
            status='failed',
            error_message=str(e)
        )
        db.session.add(record)
        db.session.commit()

        return jsonify({'success': False, 'message': f'识别失败: {str(e)}'}), 500


@bp.route('/history')
@login_required
def history():
    """识别历史"""
    page = request.args.get('page', 1, type=int)
    per_page = current_app.config['RECORDS_PER_PAGE']

    pagination = RecognitionRecord.query.filter_by(user_id=current_user.id).order_by(
        RecognitionRecord.created_at.desc()
    ).paginate(page=page, per_page=per_page, error_out=False)

    records = pagination.items

    return render_template('recognition/history.html', records=records, pagination=pagination)


@bp.route('/camera')
@login_required
def camera():
    """实时摄像头识别"""
    return render_template('recognition/camera.html')
