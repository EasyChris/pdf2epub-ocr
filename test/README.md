# Test files directory

This directory contains test PDFs and output EPUB files.

## Structure

```
test/
├── *.pdf           # Test PDF files
└── output/         # Generated EPUB files
```

## Usage

Place your test PDF files here and run:

```bash
python pdf2epub.py test/your_file.pdf -o test/output/your_file.epub
```

## Note

Test files are not included in the repository due to size and copyright considerations.
