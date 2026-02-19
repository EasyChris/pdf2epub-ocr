"""
排版分析器
"""
import re


class LayoutAnalyzer:
    def __init__(self):
        self.title_patterns = [
            r'^第[一二三四五六七八九十百千\d]+[章节部篇]',
            r'^Chapter\s+\d+',
            r'^\d+\.',
            r'^[一二三四五六七八九十]+、',
        ]
    
    def analyze_page(self, ocr_results):
        """
        分析页面布局
        返回: {
            'title': str,
            'paragraphs': [str],
            'images': [...]
        }
        """
        if not ocr_results:
            return {'title': None, 'paragraphs': [], 'images': []}
        
        # 按 Y 坐标排序
        sorted_results = sorted(ocr_results, key=lambda x: x['bbox'][0][1])
        
        title = None
        paragraphs = []
        current_para = []
        
        for item in sorted_results:
            text = item['text']
            
            # 检测标题
            if not title and self._is_title(text):
                title = text
                continue
            
            # 累积段落
            current_para.append(text)
            
            # 检测段落结束（简单规则）
            if self._is_paragraph_end(text):
                para_text = ''.join(current_para)
                if para_text.strip():
                    paragraphs.append(para_text)
                current_para = []
        
        # 处理剩余文本
        if current_para:
            para_text = ''.join(current_para)
            if para_text.strip():
                paragraphs.append(para_text)
        
        return {
            'title': title,
            'paragraphs': paragraphs,
            'images': []
        }
    
    def _is_title(self, text):
        """判断是否为标题"""
        for pattern in self.title_patterns:
            if re.match(pattern, text):
                return True
        
        # 短文本 + 不以标点结尾
        if len(text) < 30 and not text.endswith(('。', '！', '？', '.', '!', '?')):
            return True
        
        return False
    
    def _is_paragraph_end(self, text):
        """判断段落是否结束"""
        return text.endswith(('。', '！', '？', '.', '!', '?'))
    
    def merge_pages(self, pages_data):
        """合并多页数据"""
        chapters = []
        current_chapter = {
            'title': '正文',
            'content': []
        }
        
        for page_data in pages_data:
            if page_data['title']:
                # 新章节
                if current_chapter['content']:
                    chapters.append(current_chapter)
                
                current_chapter = {
                    'title': page_data['title'],
                    'content': page_data['paragraphs']
                }
            else:
                # 继续当前章节
                current_chapter['content'].extend(page_data['paragraphs'])
        
        # 添加最后一章
        if current_chapter['content']:
            chapters.append(current_chapter)
        
        return chapters
