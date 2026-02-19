"""
配置文件
"""

# OCR 配置
OCR_CONFIG = {
    'use_angle_cls': True,  # 使用方向分类器
    'lang': 'ch',           # 语言：ch(中文), en(英文)
}

# 图片配置
IMAGE_CONFIG = {
    'max_width': 1920,      # 最大宽度
    'quality': 85,          # JPEG 质量 (1-100)
    'format': 'JPEG',       # 输出格式
}

# EPUB 配置
EPUB_CONFIG = {
    'language': 'zh',       # 语言代码
    'publisher': 'PDF2EPUB-OCR',
    'css_style': '''
        body {
            font-family: "Noto Serif CJK SC", serif;
            line-height: 1.8;
            margin: 2em;
        }
        h1 {
            font-size: 1.8em;
            margin-top: 1em;
            margin-bottom: 0.5em;
        }
        h2 {
            font-size: 1.5em;
            margin-top: 0.8em;
            margin-bottom: 0.4em;
        }
        p {
            text-indent: 2em;
            margin: 0.5em 0;
        }
        img {
            max-width: 100%;
            height: auto;
            display: block;
            margin: 1em auto;
        }
    '''
}

# 性能配置
PERFORMANCE_CONFIG = {
    'batch_size': 1,        # 每次处理页数
    'memory_limit_mb': 1024,  # 内存限制 (MB)
}
