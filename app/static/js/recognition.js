/**
 * SignLang Pro - 手语识别JavaScript
 */

class RecognitionHandler {
    constructor() {
        this.uploadForm = document.getElementById('upload-form');
        this.fileInput = document.getElementById('image-input');
        this.resultContainer = document.getElementById('result-container');
        this.cameraBtn = document.getElementById('camera-btn');

        this.init();
    }

    init() {
        if (this.uploadForm) {
            this.setupUploadForm();
        }

        if (this.cameraBtn) {
            this.setupCamera();
        }
    }

    setupUploadForm() {
        this.uploadForm.addEventListener('submit', async (e) => {
            e.preventDefault();

            const file = this.fileInput.files[0];
            if (!file) {
                utils.showMessage('请选择图片文件', 'warning');
                return;
            }

            const formData = new FormData();
            formData.append('image', file);

            const submitBtn = this.uploadForm.querySelector('button[type="submit"]');
            utils.showLoading(submitBtn);

            try {
                const response = await fetch('/recognition/upload', {
                    method: 'POST',
                    body: formData
                });

                const data = await response.json();

                if (data.success) {
                    this.displayResult(data);
                    utils.showMessage('识别成功！', 'success');
                } else {
                    throw new Error(data.message || '识别失败');
                }
            } catch (error) {
                utils.showMessage('识别失败: ' + error.message, 'danger');
            } finally {
                utils.hideLoading(submitBtn);
            }
        });
    }

    displayResult(data) {
        if (!this.resultContainer) return;

        const confidencePercent = (data.confidence * 100).toFixed(2);

        let detailedHtml = '';
        if (data.detailed_results) {
            detailedHtml = data.detailed_results.map((item, index) => `
                <div class="detailed-item mb-2">
                    <div class="d-flex justify-content-between align-items-center">
                        <span>${index + 1}. ${item.label}</span>
                        <span class="badge badge-primary">${(item.confidence * 100).toFixed(2)}%</span>
                    </div>
                    <div class="progress mt-1" style="height: 5px;">
                        <div class="progress-bar" style="width: ${item.confidence * 100}%; background: linear-gradient(90deg, var(--color-cyan), var(--color-purple));"></div>
                    </div>
                </div>
            `).join('');
        }

        this.resultContainer.innerHTML = `
            <div class="glass-card p-4">
                <h3 class="mb-4">识别结果</h3>

                <div class="row">
                    <div class="col-md-6 mb-3">
                        <img src="${data.image_url}" class="img-fluid rounded" alt="识别图片">
                    </div>

                    <div class="col-md-6">
                        <div class="result-main mb-4">
                            <h4 class="text-secondary mb-2">识别内容</h4>
                            <h2 class="display-4" style="background: linear-gradient(135deg, var(--color-cyan), var(--color-purple)); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                                ${data.result}
                            </h2>
                            <div class="mt-3">
                                <span class="badge badge-success">置信度: ${confidencePercent}%</span>
                                <span class="badge badge-primary">处理时间: ${data.processing_time.toFixed(3)}s</span>
                            </div>
                        </div>

                        ${detailedHtml ? `
                            <div class="detailed-results">
                                <h5 class="text-secondary mb-3">其他可能结果</h5>
                                ${detailedHtml}
                            </div>
                        ` : ''}
                    </div>
                </div>
            </div>
        `;

        this.resultContainer.scrollIntoView({ behavior: 'smooth' });
    }

    setupCamera() {
        let stream = null;
        let video = null;
        let canvas = null;
        let isRecognizing = false;

        this.cameraBtn.addEventListener('click', async () => {
            if (!stream) {
                try {
                    stream = await navigator.mediaDevices.getUserMedia({
                        video: {
                            width: { ideal: 1280 },
                            height: { ideal: 720 }
                        }
                    });

                    // 创建视频显示区域
                    const cameraContainer = document.getElementById('camera-container');
                    cameraContainer.innerHTML = `
                        <div class="glass-card p-3">
                            <video id="camera-video" autoplay playsinline style="width: 100%; border-radius: 8px;"></video>
                            <canvas id="camera-canvas" style="display: none;"></canvas>
                            <div class="mt-3 text-center">
                                <button class="btn btn-primary" id="capture-btn">
                                    <i class="bi bi-camera"></i> 拍照识别
                                </button>
                                <button class="btn btn-danger" id="stop-camera-btn">
                                    <i class="bi bi-stop-circle"></i> 停止
                                </button>
                            </div>
                        </div>
                    `;

                    video = document.getElementById('camera-video');
                    canvas = document.getElementById('camera-canvas');
                    video.srcObject = stream;

                    // 拍照按钮
                    document.getElementById('capture-btn').addEventListener('click', () => {
                        this.captureAndRecognize(video, canvas);
                    });

                    // 停止按钮
                    document.getElementById('stop-camera-btn').addEventListener('click', () => {
                        this.stopCamera(stream);
                        stream = null;
                        cameraContainer.innerHTML = '';
                    });

                    this.cameraBtn.textContent = '关闭摄像头';
                    utils.showMessage('摄像头已开启', 'success');

                } catch (error) {
                    utils.showMessage('无法访问摄像头: ' + error.message, 'danger');
                }
            } else {
                this.stopCamera(stream);
                stream = null;
                document.getElementById('camera-container').innerHTML = '';
                this.cameraBtn.textContent = '打开摄像头';
            }
        });
    }

    async captureAndRecognize(video, canvas) {
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
        const ctx = canvas.getContext('2d');
        ctx.drawImage(video, 0, 0);

        canvas.toBlob(async (blob) => {
            const formData = new FormData();
            formData.append('image', blob, 'camera_capture.jpg');

            try {
                const response = await fetch('/recognition/upload', {
                    method: 'POST',
                    body: formData
                });

                const data = await response.json();

                if (data.success) {
                    this.displayResult(data);
                    utils.showMessage('识别成功！', 'success');
                } else {
                    throw new Error(data.message || '识别失败');
                }
            } catch (error) {
                utils.showMessage('识别失败: ' + error.message, 'danger');
            }
        }, 'image/jpeg');
    }

    stopCamera(stream) {
        stream.getTracks().forEach(track => track.stop());
    }
}

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', () => {
    new RecognitionHandler();
});
