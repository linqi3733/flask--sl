from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()
login_manager = LoginManager()

# 导入所有模型
from app.models.user import User
from app.models.admin import Admin
from app.models.recognition import RecognitionRecord
from app.models.tutorial import Tutorial, SignWord
from app.models.community import Post, Comment
from app.models.log import LoginLog, OperationLog
