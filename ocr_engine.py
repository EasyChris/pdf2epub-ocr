"""
OCR 引擎
"""
from paddleocr import PaddleOCR
from config import OCR_CONFIG
import logging

logging.getLogger('ppocr').setLevel(logging.ERROR)


class OCREngine:
    def __init__(self):
        """初始化 OCR 引擎"""
        print("正在初始化 OCR 引擎...")
        self.ocr = PaddleOCR(**OCR_CONFIG)
        print("✓ OCR 引擎初始化完成")
    
    def recognize(self, image):
        """
        识别图片中的文字
        返回: [(bbox, text, confidence), ...]
        """
        try:
            result = self.ocr.ocr(image)
            
            if not result or not result[0]:
                return []
            
            texts = []
            for line in result[0]:
                bbox = line[0]  # 坐标
                text = line[1][0]  # 文字
                conf = line[1][1]  # 置信度
                
                texts.append({
                    'bbox': bbox,
                    'text': text,
                    'confidence': conf
                })
            
            return texts
        
        except Exception as e:
            print(f"OCR 识别错误: {e}")
            return []
    
    def recognize_batch(self, images):
        """批量识别"""
        results = []
        for img in images:
            results.append(self.recognize(img))
        return results
