/**
 * SignLang Pro - 主要JavaScript功能
 */

// 全局配置
const config = {
    apiBaseUrl: '/api',
    uploadMaxSize: 16 * 1024 * 1024, // 16MB
};

// 工具函数
const utils = {
    /**
     * 格式化日期
     */
    formatDate(date) {
        const d = new Date(date);
        return d.toLocaleString('zh-CN');
    },

    /**
     * 显示提示消息
     */
    showMessage(message, type = 'info') {
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
        alertDiv.style.cssText = 'position: fixed; top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
        alertDiv.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        document.body.appendChild(alertDiv);

        // 自动关闭
        setTimeout(() => {
            alertDiv.remove();
        }, 5000);
    },

    /**
     * 显示加载状态
     */
    showLoading(element) {
        const loader = document.createElement('div');
        loader.className = 'spinner-border spinner-border-sm';
        loader.setAttribute('role', 'status');
        element.appendChild(loader);
        element.disabled = true;
    },

    /**
     * 隐藏加载状态
     */
    hideLoading(element) {
        const loader = element.querySelector('.spinner-border');
        if (loader) {
            loader.remove();
        }
        element.disabled = false;
    },

    /**
     * 文件大小格式化
     */
    formatFileSize(bytes) {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
    }
};

// 图片上传预览
function setupImagePreview() {
    const imageInputs = document.querySelectorAll('input[type="file"][accept*="image"]');

    imageInputs.forEach(input => {
        input.addEventListener('change', function(e) {
            const file = e.target.files[0];
            if (file) {
                // 检查文件大小
                if (file.size > config.uploadMaxSize) {
                    utils.showMessage('文件大小不能超过16MB', 'danger');
                    this.value = '';
                    return;
                }

                // 创建预览
                const reader = new FileReader();
                reader.onload = function(e) {
                    let preview = document.getElementById('image-preview');
                    if (!preview) {
                        preview = document.createElement('div');
                        preview.id = 'image-preview';
                        preview.className = 'mt-3';
                        input.parentElement.appendChild(preview);
                    }

                    preview.innerHTML = `
                        <img src="${e.target.result}"
                             class="img-fluid rounded"
                             style="max-height: 300px;"
                             alt="预览">
                        <p class="text-secondary mt-2">
                            文件名: ${file.name}<br>
                            大小: ${utils.formatFileSize(file.size)}
                        </p>
                    `;
                };
                reader.readAsDataURL(file);
            }
        });
    });
}

// 表单验证
function setupFormValidation() {
    const forms = document.querySelectorAll('.needs-validation');

    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!form.checkValidity()) {
                e.preventDefault();
                e.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });
}

// 确认对话框
function confirmAction(message, callback) {
    if (confirm(message)) {
        callback();
    }
}

// 搜索功能防抖
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', function() {
    // 初始化提示工具
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // 设置图片预览
    setupImagePreview();

    // 设置表单验证
    setupFormValidation();

    // 导航栏活动状态
    const currentPath = window.location.pathname;
    document.querySelectorAll('.navbar-nav .nav-link').forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    // 自动关闭alert
    const alerts = document.querySelectorAll('.alert:not(.alert-dismissible)');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    });
});

// 导出工具函数
window.utils = utils;
window.confirmAction = confirmAction;
window.debounce = debounce;
