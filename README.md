# PDF to EPUB Converter with OCR

[English](#english) | [中文](#中文)

---

## English

### 📖 Overview

A powerful PDF to EPUB converter with OCR (Optical Character Recognition) support. Convert scanned PDFs or image-based PDFs into readable EPUB ebooks with intelligent text recognition and layout analysis.

### ✨ Features

- 🔍 **OCR Recognition**: Supports Chinese and English text recognition using PaddleOCR
- 📚 **Smart Layout Analysis**: Automatically detects chapters, paragraphs, and text structure
- 🖼️ **Image Preservation**: Keeps original images from PDF with optional compression
- 📖 **EPUB Generation**: Creates standard EPUB format compatible with most e-readers
- 📊 **Progress Display**: Real-time progress bar showing conversion status
- ⚡ **Batch Processing**: Handles large PDFs with page-by-page processing
- 🎯 **Accuracy Priority**: Optimized for recognition accuracy over speed

### 🚀 Quick Start

#### Prerequisites

- Python 3.8+
- 2GB+ RAM
- 500MB+ disk space

#### Installation

```bash
# Clone the repository
git clone https://github.com/EasyChris/pdf2epub-ocr.git
cd pdf2epub-ocr

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### Usage

```bash
# Basic usage
python pdf2epub.py input.pdf

# Specify output file
python pdf2epub.py input.pdf -o output.epub

# Verbose mode (show detailed logs)
python pdf2epub.py input.pdf -v
```

### 📋 Requirements

```
paddleocr==2.7.3
paddlepaddle==2.6.2
PyMuPDF>=1.23.0
ebooklib>=0.18
Pillow>=10.0.0
tqdm>=4.65.0
numpy<2.0
```

### ⚙️ Configuration

Edit `config.py` to customize:

- **OCR Settings**: Language, detection parameters
- **Image Quality**: Compression level, max width
- **EPUB Style**: CSS styling, fonts, layout
- **Performance**: Batch size, memory limits

### 📊 Performance

- **Processing Speed**: ~6 seconds per page (CPU mode)
- **Memory Usage**: ~1.5GB (including virtual environment)
- **Disk Space**: ~1.6GB (models + dependencies)
- **Accuracy**: High accuracy for printed text

### 🏗️ Project Structure

```
pdf2epub-ocr/
├── pdf2epub.py          # Main program
├── ocr_engine.py        # OCR engine wrapper
├── epub_builder.py      # EPUB generation
├── layout_analyzer.py   # Layout analysis
├── utils.py             # Utility functions
├── config.py            # Configuration
├── requirements.txt     # Dependencies
├── README.md            # Documentation
├── README_CN.md         # Chinese documentation
├── LICENSE              # MIT License
└── test/                # Test files
    └── output/          # Output directory
```

### 🔧 Technical Details

**OCR Engine**: PaddleOCR v2.7.3
- PP-OCRv4 detection model
- PP-OCRv4 recognition model
- Supports Chinese and English

**PDF Processing**: PyMuPDF (fitz)
- Page-by-page image extraction
- 150 DPI rendering
- Preserves original quality

**EPUB Generation**: ebooklib
- Standard EPUB 3.0 format
- CSS styling support
- Table of contents generation

### 🐛 Known Issues

1. Requires specific version combination:
   - PaddleOCR 2.7.3
   - PaddlePaddle 2.6.2
   - numpy <2.0

2. First run downloads models (~18MB)

3. Processing time increases with page count

### 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### 🙏 Acknowledgments

- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) - OCR engine
- [PyMuPDF](https://github.com/pymupdf/PyMuPDF) - PDF processing
- [ebooklib](https://github.com/aerkalov/ebooklib) - EPUB generation

### 📧 Contact

- GitHub: [@EasyChris](https://github.com/EasyChris)
- Email: chris@afox.cc

---

## 中文

### 📖 项目简介

一个强大的 PDF 转 EPUB 转换器，支持 OCR（光学字符识别）。可以将扫描版 PDF 或图片型 PDF 转换为可阅读的 EPUB 电子书，具有智能文字识别和排版分析功能。

### ✨ 功能特点

- 🔍 **OCR 识别**：使用 PaddleOCR 支持中英文文字识别
- 📚 **智能排版分析**：自动检测章节、段落和文本结构
- 🖼️ **图片保留**：保留 PDF 中的原始图片，支持可选压缩
- 📖 **EPUB 生成**：创建标准 EPUB 格式，兼容大多数电子书阅读器
- 📊 **进度显示**：实时进度条显示转换状态
- ⚡ **批量处理**：逐页处理，支持大型 PDF 文件
- 🎯 **准确度优先**：优化识别准确度而非速度

### 🚀 快速开始

#### 环境要求

- Python 3.8+
- 2GB+ 内存
- 500MB+ 磁盘空间

#### 安装步骤

```bash
# 克隆仓库
git clone https://github.com/EasyChris/pdf2epub-ocr.git
cd pdf2epub-ocr

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

#### 使用方法

```bash
# 基本用法
python pdf2epub.py input.pdf

# 指定输出文件
python pdf2epub.py input.pdf -o output.epub

# 详细模式（显示详细日志）
python pdf2epub.py input.pdf -v
```

### 📋 依赖要求

```
paddleocr==2.7.3
paddlepaddle==2.6.2
PyMuPDF>=1.23.0
ebooklib>=0.18
Pillow>=10.0.0
tqdm>=4.65.0
numpy<2.0
```

### ⚙️ 配置说明

编辑 `config.py` 自定义：

- **OCR 设置**：语言、检测参数
- **图片质量**：压缩级别、最大宽度
- **EPUB 样式**：CSS 样式、字体、布局
- **性能参数**：批处理大小、内存限制

### 📊 性能指标

- **处理速度**：约 6 秒/页（CPU 模式）
- **内存占用**：约 1.5GB（包含虚拟环境）
- **磁盘空间**：约 1.6GB（模型 + 依赖）
- **识别准确度**：印刷体文字高准确度

### 🏗️ 项目结构

```
pdf2epub-ocr/
├── pdf2epub.py          # 主程序
├── ocr_engine.py        # OCR 引擎封装
├── epub_builder.py      # EPUB 生成器
├── layout_analyzer.py   # 排版分析器
├── utils.py             # 工具函数
├── config.py            # 配置文件
├── requirements.txt     # 依赖列表
├── README.md            # 英文文档
├── README_CN.md         # 中文文档
├── LICENSE              # MIT 许可证
└── test/                # 测试文件
    └── output/          # 输出目录
```

### 🔧 技术细节

**OCR 引擎**：PaddleOCR v2.7.3
- PP-OCRv4 检测模型
- PP-OCRv4 识别模型
- 支持中英文识别

**PDF 处理**：PyMuPDF (fitz)
- 逐页图像提取
- 150 DPI 渲染
- 保持原始质量

**EPUB 生成**：ebooklib
- 标准 EPUB 3.0 格式
- CSS 样式支持
- 自动生成目录

### 🐛 已知问题

1. 需要特定版本组合：
   - PaddleOCR 2.7.3
   - PaddlePaddle 2.6.2
   - numpy <2.0

2. 首次运行需要下载模型（约 18MB）

3. 处理时间随页数增加而增长

### 🤝 贡献指南

欢迎贡献！请随时提交 Pull Request。

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

### 📝 开源协议

本项目采用 MIT 协议 - 详见 [LICENSE](LICENSE) 文件

### 🙏 致谢

- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) - OCR 引擎
- [PyMuPDF](https://github.com/pymupdf/PyMuPDF) - PDF 处理
- [ebooklib](https://github.com/aerkalov/ebooklib) - EPUB 生成

### 📧 联系方式

- GitHub: [@EasyChris](https://github.com/EasyChris)
- 邮箱: chris@afox.cc

---

## 示例

### 转换效果

**输入**：扫描版 PDF（192 页）
**输出**：EPUB 电子书（396 KB）
**耗时**：约 20 分钟
**识别章节**：192 个

### 命令示例

```bash
# 转换中文 PDF
python pdf2epub.py chinese_book.pdf -o chinese_book.epub

# 转换英文 PDF
python pdf2epub.py english_book.pdf -o english_book.epub

# 详细模式查看识别过程
python pdf2epub.py book.pdf -v
```

---

**Star ⭐ this repository if you find it helpful!**

**如果觉得有帮助，请给个 Star ⭐！**
