import os
import numpy as np
from PIL import Image
import cv2


class RecognitionService:
    """手语识别服务"""

    def __init__(self, model_path=None):
        """初始化识别服务"""
        self.model_path = model_path
        self.model = None
        self.labels = self._get_labels()

        # 如果模型存在，加载模型
        if model_path and os.path.exists(model_path):
            self._load_model()

    def _get_labels(self):
        """获取标签列表（手语词汇）"""
        # 这里定义常见的手语标签
        return [
            '你好', '谢谢', '再见', '是', '不是',
            '我', '你', '他', '爱', '学习',
            '吃饭', '喝水', '睡觉', '工作', '家',
            '学校', '医院', '朋友', '家人', '老师',
            '数字1', '数字2', '数字3', '数字4', '数字5',
            '字母A', '字母B', '字母C', '字母D', '字母E'
        ]

    def _load_model(self):
        """加载AI模型"""
        try:
            # 这里应该加载实际的TensorFlow/PyTorch模型
            # 例如: self.model = tf.keras.models.load_model(self.model_path)
            # 目前使用模拟模型
            pass
        except Exception as e:
            print(f"模型加载失败: {e}")
            self.model = None

    def preprocess_image(self, image_path):
        """预处理图片"""
        try:
            # 读取图片
            img = Image.open(image_path)

            # 转换为RGB
            if img.mode != 'RGB':
                img = img.convert('RGB')

            # 调整大小
            img = img.resize((224, 224))

            # 转换为numpy数组
            img_array = np.array(img)

            # 归一化
            img_array = img_array / 255.0

            # 扩展维度
            img_array = np.expand_dims(img_array, axis=0)

            return img_array

        except Exception as e:
            raise Exception(f"图片预处理失败: {e}")

    def recognize_image(self, image_path):
        """识别图片中的手语

        Args:
            image_path: 图片路径

        Returns:
            dict: 识别结果，包含result（识别结果）、confidence（置信度）、detailed_results（详细结果列表）
        """
        try:
            # 预处理图片
            processed_img = self.preprocess_image(image_path)

            # 如果模型存在，使用模型进行预测
            if self.model:
                predictions = self.model.predict(processed_img)
                predicted_class = np.argmax(predictions[0])
                confidence = float(predictions[0][predicted_class])

                # 获取前5个可能的结果
                top_5_indices = np.argsort(predictions[0])[-5:][::-1]
                detailed_results = [
                    {
                        'label': self.labels[idx] if idx < len(self.labels) else f'未知{idx}',
                        'confidence': float(predictions[0][idx])
                    }
                    for idx in top_5_indices
                ]

                result = self.labels[predicted_class] if predicted_class < len(self.labels) else '未知'

            else:
                # 模拟识别结果（用于演示）
                import random
                result = random.choice(self.labels)
                confidence = random.uniform(0.75, 0.98)

                # 生成模拟的详细结果
                detailed_results = []
                used_labels = set()
                used_labels.add(result)

                detailed_results.append({
                    'label': result,
                    'confidence': confidence
                })

                # 添加其他可能的结果
                for _ in range(4):
                    label = random.choice(self.labels)
                    while label in used_labels:
                        label = random.choice(self.labels)
                    used_labels.add(label)

                    detailed_results.append({
                        'label': label,
                        'confidence': random.uniform(0.1, confidence - 0.1)
                    })

                # 按置信度排序
                detailed_results.sort(key=lambda x: x['confidence'], reverse=True)

            return {
                'result': result,
                'confidence': confidence,
                'detailed_results': detailed_results
            }

        except Exception as e:
            raise Exception(f"识别失败: {e}")

    def recognize_video_frame(self, frame):
        """识别视频帧中的手语

        Args:
            frame: OpenCV格式的视频帧

        Returns:
            dict: 识别结果
        """
        try:
            # 将OpenCV帧转换为PIL Image
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_img = Image.fromarray(frame_rgb)

            # 保存临时图片
            temp_path = '/tmp/temp_frame.jpg'
            pil_img.save(temp_path)

            # 识别
            result = self.recognize_image(temp_path)

            # 删除临时文件
            if os.path.exists(temp_path):
                os.remove(temp_path)

            return result

        except Exception as e:
            raise Exception(f"视频帧识别失败: {e}")
