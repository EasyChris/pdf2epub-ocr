#!/usr/bin/env python3
"""
PDF to EPUB Converter with OCR
主程序
"""
import argparse
import sys
import os
import time
from pathlib import Path
import fitz  # PyMuPDF
from PIL import Image
import io
from tqdm import tqdm

from ocr_engine import OCREngine
from layout_analyzer import LayoutAnalyzer
from epub_builder import EPUBBuilder
from utils import compress_image, clean_text, ensure_dir, format_size


class PDF2EPUB:
    def __init__(self, pdf_path, output_path=None, verbose=False):
        self.pdf_path = pdf_path
        self.output_path = output_path or pdf_path.replace('.pdf', '.epub')
        self.verbose = verbose
        
        # 初始化组件
        print("=" * 50)
        print("PDF to EPUB Converter with OCR")
        print("=" * 50)
        
        self.ocr = OCREngine()
        self.analyzer = LayoutAnalyzer()
        
        # 打开 PDF
        print(f"\n正在打开 PDF: {pdf_path}")
        self.doc = fitz.open(pdf_path)
        self.total_pages = len(self.doc)
        print(f"✓ PDF 页数: {self.total_pages}")
    
    def extract_page_image(self, page_num):
        """提取页面为图像"""
        page = self.doc[page_num]
        
        # 转换为图像 (150 DPI)
        mat = fitz.Matrix(150/72, 150/72)
        pix = page.get_pixmap(matrix=mat)
        
        # 转换为 PIL Image
        img_data = pix.tobytes("png")
        image = Image.open(io.BytesIO(img_data))
        
        # 转换为 numpy 数组 (PaddleOCR 需要)
        import numpy as np
        image_array = np.array(image)
        
        return image_array
    
    def process_page(self, page_num):
        """处理单页"""
        if self.verbose:
            print(f"\n处理第 {page_num + 1}/{self.total_pages} 页...")
        
        # 提取图像
        image = self.extract_page_image(page_num)
        
        # OCR 识别
        ocr_results = self.ocr.recognize(image)
        
        if self.verbose:
            print(f"  识别到 {len(ocr_results)} 个文本块")
        
        # 分析布局
        page_data = self.analyzer.analyze_page(ocr_results)
        
        return page_data
    
    def convert(self):
        """执行转换"""
        start_time = time.time()
        
        print(f"\n开始转换...")
        print(f"输出文件: {self.output_path}\n")
        
        # 处理所有页面
        pages_data = []
        
        with tqdm(total=self.total_pages, desc="处理进度") as pbar:
            for page_num in range(self.total_pages):
                try:
                    page_data = self.process_page(page_num)
                    pages_data.append(page_data)
                    pbar.update(1)
                except Exception as e:
                    print(f"\n警告: 第 {page_num + 1} 页处理失败: {e}")
                    pbar.update(1)
                    continue
        
        # 合并章节
        print("\n正在分析章节结构...")
        chapters = self.analyzer.merge_pages(pages_data)
        print(f"✓ 识别到 {len(chapters)} 个章节")
        
        # 生成 EPUB
        print("\n正在生成 EPUB...")
        
        # 获取书名
        book_title = Path(self.pdf_path).stem
        builder = EPUBBuilder(title=book_title, author="Unknown")
        
        for chapter in chapters:
            builder.add_chapter(
                title=chapter['title'],
                content=chapter['content']
            )
        
        file_size = builder.build(self.output_path)
        
        # 完成
        elapsed = time.time() - start_time
        
        print("\n" + "=" * 50)
        print("✓ 转换完成!")
        print("=" * 50)
        print(f"输出文件: {self.output_path}")
        print(f"文件大小: {format_size(file_size)}")
        print(f"总页数: {self.total_pages}")
        print(f"章节数: {len(chapters)}")
        print(f"耗时: {elapsed:.1f} 秒")
        print("=" * 50)
        
        return self.output_path


def main():
    parser = argparse.ArgumentParser(
        description='PDF to EPUB Converter with OCR'
    )
    parser.add_argument('input', help='输入 PDF 文件')
    parser.add_argument('-o', '--output', help='输出 EPUB 文件')
    parser.add_argument('-v', '--verbose', action='store_true', help='显示详细日志')
    
    args = parser.parse_args()
    
    # 检查输入文件
    if not os.path.exists(args.input):
        print(f"错误: 文件不存在: {args.input}")
        sys.exit(1)
    
    if not args.input.lower().endswith('.pdf'):
        print(f"错误: 输入文件必须是 PDF 格式")
        sys.exit(1)
    
    # 执行转换
    try:
        converter = PDF2EPUB(
            pdf_path=args.input,
            output_path=args.output,
            verbose=args.verbose
        )
        converter.convert()
    
    except KeyboardInterrupt:
        print("\n\n用户中断")
        sys.exit(1)
    
    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
