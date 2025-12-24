#!/usr/bin/env python3
"""
SignLang Pro - 智能手语识别与学习平台
启动脚本
"""

import os
from app import create_app, db
from app.models import User, Admin, RecognitionRecord, Tutorial, SignWord, Post, Comment, LoginLog, OperationLog
from flask_migrate import Migrate

# 创建应用实例
app = create_app(os.getenv('FLASK_ENV', 'development'))
migrate = Migrate(app, db)


@app.shell_context_processor
def make_shell_context():
    """为Flask shell提供上下文"""
    return {
        'db': db,
        'User': User,
        'Admin': Admin,
        'RecognitionRecord': RecognitionRecord,
        'Tutorial': Tutorial,
        'SignWord': SignWord,
        'Post': Post,
        'Comment': Comment,
        'LoginLog': LoginLog,
        'OperationLog': OperationLog
    }


@app.cli.command()
def init_db():
    """初始化数据库"""
    db.create_all()
    print('数据库初始化完成！')


@app.cli.command()
def create_admin():
    """创建管理员账号"""
    username = input('管理员用户名: ')
    password = input('密码: ')

    admin = Admin(username=username, role='super_admin')
    admin.set_password(password)

    db.session.add(admin)
    db.session.commit()

    print(f'管理员 {username} 创建成功！')


@app.cli.command()
def seed_data():
    """填充测试数据"""
    # 创建测试用户
    if not User.query.filter_by(username='demo').first():
        user = User(
            username='demo',
            email='demo@example.com'
        )
        user.set_password('demo123')
        db.session.add(user)

    # 创建测试教程
    if Tutorial.query.count() == 0:
        tutorials = [
            Tutorial(
                title='手语入门：认识手语',
                content='手语是一种视觉语言，通过手势、表情和身体动作来传递信息。本教程将带您了解手语的基础知识...',
                category='基础教程',
                difficulty='beginner',
                views=150,
                likes=45,
                author_name='系统'
            ),
            Tutorial(
                title='日常手语词汇学习',
                content='学习日常生活中常用的手语词汇，包括问候、感谢、道歉等基本表达...',
                category='基础教程',
                difficulty='beginner',
                views=280,
                likes=78,
                author_name='系统'
            ),
            Tutorial(
                title='手语数字和字母',
                content='掌握手语中的数字表达和字母拼写，这是学习手语的重要基础...',
                category='基础教程',
                difficulty='beginner',
                views=320,
                likes=92,
                author_name='系统'
            ),
            Tutorial(
                title='进阶手语：情感表达',
                content='学习如何用手语表达复杂的情感和想法，提升您的手语交流能力...',
                category='进阶教程',
                difficulty='intermediate',
                views=180,
                likes=56,
                author_name='系统'
            ),
        ]
        db.session.add_all(tutorials)

    # 创建测试手语词汇
    if SignWord.query.count() == 0:
        words = [
            SignWord(word='你好', pinyin='nǐ hǎo', description='常用问候语', category='日常用语'),
            SignWord(word='谢谢', pinyin='xiè xie', description='表达感谢', category='日常用语'),
            SignWord(word='对不起', pinyin='duì bu qǐ', description='表达歉意', category='日常用语'),
            SignWord(word='再见', pinyin='zài jiàn', description='告别用语', category='日常用语'),
            SignWord(word='我', pinyin='wǒ', description='第一人称代词', category='人称'),
            SignWord(word='你', pinyin='nǐ', description='第二人称代词', category='人称'),
            SignWord(word='他', pinyin='tā', description='第三人称代词', category='人称'),
            SignWord(word='爱', pinyin='ài', description='表达喜欢、热爱', category='情感'),
            SignWord(word='学习', pinyin='xué xí', description='学习、求知', category='动作'),
            SignWord(word='工作', pinyin='gōng zuò', description='工作', category='动作'),
        ]
        db.session.add_all(words)

    db.session.commit()
    print('测试数据填充完成！')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
