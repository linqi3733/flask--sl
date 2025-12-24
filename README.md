# SignLang Pro - 智能手语识别与学习平台

![SignLang Pro](https://img.shields.io/badge/SignLang-Pro-00d4ff)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 📖 项目简介

SignLang Pro 是一个基于深度学习的智能手语识别与学习平台。通过AI技术，为用户提供手语识别、学习教程、词典查询和社区交流等功能，旨在打破沟通障碍，让手语学习更加简单高效。

### ✨ 核心功能

- 🎯 **智能识别**：基于深度学习的手语识别，支持图片上传和实时摄像头识别
- 📚 **系统学习**：丰富的手语教程和词典，从基础到进阶
- 👥 **社区交流**：活跃的学习社区，分享经验、交流心得
- 📊 **数据统计**：完整的学习记录和数据分析
- 🎨 **科技感UI**：深色主题，玻璃态效果，渐变发光边框

## 🚀 技术栈

### 后端
- **Flask 3.0.0** - Web框架
- **SQLAlchemy** - ORM数据库
- **Flask-Login** - 用户认证
- **Flask-Migrate** - 数据库迁移
- **Werkzeug** - 安全工具

### 前端
- **Bootstrap 5** - UI框架
- **自定义CSS** - 科技感深色主题
- **Vanilla JavaScript** - 交互功能

### AI/ML
- **TensorFlow/PyTorch** - 深度学习框架
- **OpenCV** - 图像处理
- **NumPy** - 数值计算

## 📦 项目结构

```
signlang_pro/
├── app/
│   ├── __init__.py              # Flask应用初始化
│   ├── config.py                # 配置文件
│   ├── models/                  # 数据模型
│   │   ├── user.py              # 用户模型
│   │   ├── admin.py             # 管理员模型
│   │   ├── recognition.py       # 识别记录模型
│   │   ├── tutorial.py          # 教程模型
│   │   ├── community.py         # 社区模型
│   │   └── log.py               # 日志模型
│   ├── routes/                  # 路由蓝图
│   │   ├── main.py              # 主页路由
│   │   ├── auth.py              # 认证路由
│   │   ├── recognition.py       # 识别路由
│   │   ├── learning.py          # 学习路由
│   │   ├── community.py         # 社区路由
│   │   └── admin/               # 管理后台路由
│   ├── services/                # 业务逻辑
│   │   └── recognition_service.py  # 识别服务
│   ├── static/                  # 静态资源
│   │   ├── css/                 # 样式文件
│   │   ├── js/                  # JavaScript文件
│   │   └── uploads/             # 上传文件
│   └── templates/               # 模板文件
│       ├── base.html            # 基础模板
│       ├── main/                # 主页模板
│       ├── auth/                # 认证模板
│       ├── recognition/         # 识别模板
│       ├── learning/            # 学习模板
│       ├── community/           # 社区模板
│       └── admin/               # 管理后台模板
├── ai_models/                   # AI模型文件
├── migrations/                  # 数据库迁移
├── requirements.txt             # 依赖包
├── run.py                       # 启动脚本
└── README.md                    # 项目文档
```

## 🔧 安装与运行

### 环境要求

- Python 3.8+
- pip
- virtualenv (推荐)

### 安装步骤

1. **克隆项目**
```bash
git clone <repository-url>
cd signlang_pro
```

2. **创建虚拟环境**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

3. **安装依赖**
```bash
pip install -r requirements.txt
```

4. **配置环境变量**
```bash
cp .env.example .env
# 编辑 .env 文件，设置必要的配置
```

5. **初始化数据库**
```bash
flask init-db
```

6. **填充测试数据（可选）**
```bash
flask seed-data
```

7. **创建管理员账号**
```bash
flask create-admin
```

8. **运行应用**
```bash
python run.py
```

访问 http://localhost:5000 查看应用

## 🎯 快速开始

### 普通用户

1. 访问首页，点击"立即注册"创建账号
2. 登录后，进入"手语识别"页面
3. 上传手语图片或使用摄像头进行识别
4. 查看"学习教程"和"手语词典"学习手语知识
5. 在"社区"分享交流学习心得

### 管理员

1. 访问 `/admin/login` 进入管理后台
2. 使用管理员账号登录
3. 查看系统统计数据
4. 管理用户、内容和日志

## 📱 功能模块

### 1. 手语识别
- 图片上传识别
- 实时摄像头识别
- 识别历史记录
- 置信度显示

### 2. 学习模块
- 手语教程（基础/进阶/高级）
- 手语词典
- 练习测试

### 3. 社区模块
- 发布帖子
- 评论互动
- 点赞收藏

### 4. 管理后台
- 用户管理
- 内容管理
- 数据统计
- 日志查看

## 🎨 界面预览

- **深色科技主题**：使用深蓝/黑色背景，营造科技感氛围
- **玻璃态效果**：半透明卡片with毛玻璃效果
- **渐变发光**：青色/紫色/绿色渐变边框和按钮
- **流畅动画**：悬停效果和过渡动画

## 🔐 安全特性

- 密码哈希存储（Werkzeug）
- CSRF保护
- SQL注入防护
- XSS防护
- 会话管理

## 📈 未来计划

- [ ] 集成真实的AI手语识别模型
- [ ] 支持视频识别
- [ ] 多语言支持
- [ ] 移动端App
- [ ] 实时手语翻译
- [ ] 手语学习进度跟踪
- [ ] 在线手语课程

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 开源协议

本项目采用 MIT 协议开源。

## 👨‍💻 作者

SignLang Pro Team

## 📞 联系方式

- Email: contact@signlang.pro
- GitHub: https://github.com/yourusername/signlang-pro

---

**让沟通无障碍 | Breaking Communication Barriers**
