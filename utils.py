"""
工具函数
"""
import os
from PIL import Image
from config import IMAGE_CONFIG


def compress_image(image, max_width=None):
    """压缩图片"""
    if max_width is None:
        max_width = IMAGE_CONFIG['max_width']
    
    width, height = image.size
    if width > max_width:
        ratio = max_width / width
        new_size = (max_width, int(height * ratio))
        image = image.resize(new_size, Image.Resampling.LANCZOS)
    
    return image


def clean_text(text):
    """清理文本"""
    if not text:
        return ""
    
    # 移除多余空白
    text = ' '.join(text.split())
    # 移除特殊字符
    text = text.replace('\x00', '')
    
    return text.strip()


def ensure_dir(path):
    """确保目录存在"""
    os.makedirs(path, exist_ok=True)


def format_size(bytes_size):
    """格式化文件大小"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_size < 1024.0:
            return f"{bytes_size:.2f} {unit}"
        bytes_size /= 1024.0
    return f"{bytes_size:.2f} TB"
