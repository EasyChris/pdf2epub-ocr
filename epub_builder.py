"""
EPUB 生成器
"""
from ebooklib import epub
from config import EPUB_CONFIG
import os


class EPUBBuilder:
    def __init__(self, title="未命名", author="Unknown"):
        self.book = epub.EpubBook()
        self.book.set_identifier(f'pdf2epub_{title}')
        self.book.set_title(title)
        self.book.set_language(EPUB_CONFIG['language'])
        self.book.add_author(author)
        self.book.add_metadata('DC', 'publisher', EPUB_CONFIG['publisher'])
        
        self.chapters = []
        self.toc = []
        self.spine = ['nav']
        
        # 添加 CSS
        self._add_css()
    
    def _add_css(self):
        """添加样式"""
        css = epub.EpubItem(
            uid="style",
            file_name="style.css",
            media_type="text/css",
            content=EPUB_CONFIG['css_style']
        )
        self.book.add_item(css)
        self.default_css = css
    
    def add_chapter(self, title, content, images=None):
        """添加章节"""
        chapter_id = f'chapter_{len(self.chapters) + 1}'
        
        # 构建 HTML 内容
        html_content = f'<h1>{title}</h1>'
        
        for para in content:
            if para.strip():
                html_content += f'<p>{para}</p>'
        
        # 添加图片
        if images:
            for img_data in images:
                img_id = f'img_{chapter_id}_{len(images)}'
                html_content += f'<img src="{img_id}.jpg" alt="图片"/>'
        
        # 创建章节
        chapter = epub.EpubHtml(
            title=title,
            file_name=f'{chapter_id}.xhtml',
            lang=EPUB_CONFIG['language']
        )
        chapter.content = html_content
        chapter.add_item(self.default_css)
        
        self.book.add_item(chapter)
        self.chapters.append(chapter)
        self.toc.append(chapter)
        self.spine.append(chapter)
    
    def add_image(self, image_data, image_name):
        """添加图片"""
        img = epub.EpubItem(
            uid=image_name,
            file_name=f'{image_name}.jpg',
            media_type='image/jpeg',
            content=image_data
        )
        self.book.add_item(img)
    
    def build(self, output_path):
        """生成 EPUB 文件"""
        # 设置目录
        self.book.toc = tuple(self.toc)
        
        # 添加导航
        self.book.add_item(epub.EpubNcx())
        self.book.add_item(epub.EpubNav())
        
        # 设置 spine
        self.book.spine = self.spine
        
        # 写入文件
        epub.write_epub(output_path, self.book)
        
        file_size = os.path.getsize(output_path)
        return file_size
