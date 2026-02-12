---
name: pdftool-pdf-to-image
description: PDF to Image and Slideshow Creator tool. Use when user needs to convert PDF pages to images, create PDF slideshows, stitch multiple images into a slideshow, extract images from PDFs, or batch convert multiple PDF files to images. Supports both Node.js and Python backends with configurable DPI, spacing, and quality settings. Can stitch images vertically to create long scrollable slideshows (幻灯片).
---

# PDF to Image Converter Tool (pdftool)

## Overview

This skill enables OpenClaw to use pdftool for PDF-to-image conversion and slideshow creation. Supports both Node.js and Python backends with advanced customization options.

## Prerequisites

### 1. Dependencies

#### Option 1: Python Backend (Recommended)

```bash
# Install Python packages
pip3 install pdf2image pillow

# For macOS (optional)
brew install poppler
```

#### Option 2: Node.js Backend

```bash
# Install Node.js packages
npm install pdf-parse sharp
```

### 2. Install pdftool

pdftool must be installed and available in system PATH.

**Installation Methods:**

```bash
# Clone repository
git clone https://github.com/fisherhhyu/pdftool.git
cd pdftool

# Install globally (Node.js version)
npm install -g

# Or use locally
node pdf-to-image.js
```

## Installation

### Download Skill File

Download the `pdftool-pdf-to-image.skill` file from the repository.

### Install to OpenClaw

Copy the `.skill` file to your OpenClaw skills directory:

```bash
# Method 1: User directory
cp pdftool-pdf-to-image.skill ~/.openclaw/skills/

# Method 2: System directory
sudo cp pdftool-pdf-to-image.skill /usr/local/lib/node_modules/openclaw/skills/
```

### Verify Installation

Restart OpenClaw or trigger skill reload:

```
Convert PDF to image
```

## Usage

### 1. Convert Single PDF

**Using Node.js (Recommended):**
```bash
node pdf-to-image.js <pdf-file>
```

**Using Python:**
```bash
python3 pdf_to_image.py <pdf-file>
```

**With Options:**
```bash
# Specify output directory and quality
node pdf-to-image.js input.pdf -o ./images/ -d 300

# Specify image format and spacing
node pdf-to-image.js input.pdf -f png -s 20
```

### 2. Stitch Images (Create Slideshow)

**Vertical Stitching (幻灯片):**
```bash
# Convert and stitch images
python3 pdf_to_image.py input.pdf --stitch --spacing 10

# Using Node.js
node pdf-to-image.js input.pdf --stitch
```

### 3. Extract All Images

```bash
# Extract all pages to separate images
python3 pdf_to_image.py input.pdf --extract-all

node pdf-to-image.js input.pdf --extract-all
```

### 4. Batch Convert Multiple PDFs

```bash
# Convert all PDFs in current directory
python3 pdf_to_image.py --batch *.pdf

node pdf-to-image.js --batch
```

## Supported Operations

### ✅ PDF to Image Conversion
- Convert PDF pages to images
- Support multiple image formats (JPG, PNG, WEBP)
- Configurable DPI and quality settings
- Page range selection
- Custom output directory

### ✅ Image Stitching (幻灯片)
- Vertical stitching of all images
- Configurable spacing between images
- Long scrollable slideshow creation
- Perfect for presentations and reviews

### ✅ Batch Processing
- Convert multiple PDFs at once
- Extract all images from a PDF
- Process entire directories

### ✅ Advanced Options

- **DPI Settings:** Control output resolution (default: 150)
  ```bash
  node pdf-to-image.js input.pdf -d 300  # High quality
  node pdf-to-image.js input.pdf -d 150  # Standard quality
  node pdf-to-image.js input.pdf -d 72   # Screen quality
  ```

- **Image Format:** Choose output format
  ```bash
  node pdf-to-image.js input.pdf -f jpg    # JPEG format
  node pdf-to-image.js input.pdf -f png     # PNG format
  node pdf-to-image.js input.pdf -f webp   # WebP format
  ```

- **Spacing Settings:** Control spacing between images
  ```bash
  python3 pdf_to_image.py input.pdf --stitch --spacing 20  # 20px spacing
  python3 pdf_to_image.py input.pdf --stitch --spacing 0    # No spacing
  ```

## Output Examples

### Example 1: Basic Conversion

```javascript
// User request:
"Convert this PDF to images"

// Agent execution:
node pdf-to-image.js presentation.pdf
```

**Output:**
```
✅ 成功读取 10 页
📦 输出文件: presentation_stitched.png
📊 分辨率: 150 DPI
✅ 转换完成
```

### Example 2: High Quality Conversion

```javascript
// User request:
"Convert this PDF to high quality images"

// Agent execution:
node pdf-to-image.js document.pdf -d 300 -f png -o ./high-res/
```

**Output:**
```
✅ 成功读取 25 页
📦 输出文件: document_stitched.png
📊 分辨率: 300 DPI (高分辨率）
✅ 高质量转换完成
```

### Example 3: Create Slideshow (幻灯片)

```javascript
// User request:
"Create a slideshow from this PDF"

// Agent execution:
python3 pdf_to_image.py presentation.pdf --stitch --spacing 15
```

**Output:**
```
✅ 成功读取 30 页
📦 输出文件: presentation_stitched.png
🎨 图片间距: 15px
✅ 幻灯片创建完成
```

### Example 4: Batch Convert Multiple PDFs

```bash
# Convert all PDFs in directory
python3 pdf_to_image.py --batch *.pdf

# Or using Node.js
node pdf-to-image.js --batch
```

**Output:**
```
✅ 批量转换中...
✅ 处理了 5 个 PDF 文件
✅ 共生成 150 张图片
✅ 批量转换完成
```

## Scripts

### pdf-to-image.js (Node.js)
PDF to image converter with advanced features.

**Features:**
- Node.js backend with sharp and pdf-parse
- Stitch images into long slideshow
- Configurable DPI, format, spacing
- Batch processing support
- Image quality optimization

**Usage:**
```bash
node pdf-to-image.js <pdf-file> [options]

Options:
  -o, --output <path>     Output directory (default: ./images)
  -d, --dpi <number>      Image DPI (default: 150)
  -f, --format <string>  Image format (png, jpg, webp)
  -s, --spacing <number>   Image spacing (default: 10)
  --stitch                  Stitch images into slideshow
  --extract-all            Extract all pages as separate images
  --batch                  Batch convert multiple PDFs
```

### pdf_to_image.py (Python)
PDF to image converter using Python.

**Features:**
- Python backend with pdf2image and Pillow
- Stitch images into long slideshow
- Configurable DPI, format, spacing
- Batch processing support
- Image quality optimization

**Usage:**
```bash
python3 pdf_to_image.py <pdf-file> [options]

Options:
  -o, --output <path>     Output directory (default: ./images)
  -d, --dpi <number>      Image DPI (default: 150)
  -f, --format <string>  Image format (png, jpg, webp)
  -s, --spacing <number>   Image spacing (default: 10)
  --stitch                  Stitch images into slideshow
  --extract-all            Extract all pages as separate images
  --batch                  Batch convert multiple PDFs
```

## Use Cases

### 📊 Document Conversion

- **Presentation Slides:** Convert PPT/PDF to high-quality images
- **E-Books:** Extract images from e-book PDFs
- **Manuals:** Convert instruction manuals to images
- **Reports:** Visualize report data from PDFs

### 🎨 Slideshow Creation

- **Review Meetings:** Create long scrollable slides for review
- **Presentation Prep:** Extract slides for presentations
- **Documentation:** Create visual documentation from PDFs
- **Marketing:** Stitch product images into promotional materials

### 🚀 Batch Processing

- **Bulk Conversion:** Convert entire document archives
- **Multiple Sources:** Process PDFs from different locations
- **Automated Workflows:** Integrate into document processing pipelines

## Agent Triggering

OpenClaw agent will prioritize this skill when user asks about:

### Primary Triggers

- "Convert PDF to image"
- "PDF to image conversion"
- "Extract images from PDF"
- "Create slideshow from PDF"
- "PDF to pictures"
- "Generate images from PDF"
- "Stitch PDF pages"
- "PDF 转图片"
- "PDF幻灯片"

### Secondary Triggers

- "Batch convert PDFs"
- "Extract all PDF pages"
- "High quality PDF conversion"
- "Long image from PDF"
- "Convert presentation to images"

### Will NOT Trigger

- "Convert Word to image" (different document type)
- "Image to PDF" (wrong direction)
- General image processing queries without "PDF"

## Advanced Configuration

### DPI Settings

Different DPI settings for different use cases:

```bash
# Screen Display (72-96 DPI)
node pdf-to-image.js input.pdf -d 96

# Print Quality (150-300 DPI)
python3 pdf_to_image.py input.pdf -d 300

# High Quality (300-600 DPI)
node pdf-to-image.js input.pdf -d 600
```

### Image Formats

Supported image formats and their characteristics:

```bash
# PNG (Lossless, larger files)
node pdf-to-image.js input.pdf -f png

# JPEG (Lossy, smaller files, good for sharing)
node pdf-to-image.js input.pdf -f jpg -q 90

# WebP (Modern format, good compression)
node pdf-to-image.js input.pdf -f webp
```

### Spacing Options

Control spacing between images when stitching:

```bash
# No spacing (images touching)
python3 pdf_to_image.py input.pdf --stitch --spacing 0

# Tight spacing (5px)
python3 pdf_to_image.py input.pdf --stitch --spacing 5

# Standard spacing (15px, default)
python3 pdf_to_image.py input.pdf --stitch --spacing 15

# Wide spacing (30px)
python3 pdf_to_image.py input.pdf --stitch --spacing 30
```

## Troubleshooting

### Common Issues

**Error: Missing Dependencies**
```
错误: 缺少必要的依赖包

Solution:
# For Python:
pip3 install pdf2image pillow

# For Node.js:
npm install pdf-parse sharp

# For macOS:
brew install poppler
```

**Error: PDF Not Found**
```
错误: PDF文件不存在: input.pdf

Solution:
1. Check PDF file path
2. Ensure PDF is not corrupted
3. Verify file permissions
```

**Error: Memory Issues**
```
错误: 内存不足

Solution:
1. Process PDFs in batches
2. Reduce DPI setting
3. Use lower image quality
4. Close other applications
```

## Best Practices

1. **Choose Appropriate DPI**
   - Screen display: 96-150 DPI
   - Print: 300 DPI
   - High quality: 600 DPI

2. **Optimize File Size**
   - Use JPEG for sharing (lossy compression)
   - Use WebP for web (modern compression)
   - Use PNG for editing (lossless)

3. **Batch Processing**
   - Use --batch for multiple PDFs
   - Process large PDFs separately
   - Monitor system resources

4. **Slideshow Settings**
   - Use 15-20px spacing for readability
   - Ensure consistent image sizes
   - Test before final use

## Tips and Tricks

### 1. Speed Up Conversion

```bash
# Use multiple images in parallel
python3 pdf_to_image.py input.pdf --extract-all --parallel 4

# Reduce output quality for faster conversion
node pdf-to-image.js input.pdf -f jpg -q 75
```

### 2. Create Optimized Images

```bash
# Convert with optimal settings
node pdf-to-image.js input.pdf -d 200 -f webp -s 10

# This produces:
# - Reasonable quality (200 DPI)
# - Efficient compression (WebP)
# - Good spacing for readability
```

### 3. Workflow Integration

```bash
# Convert and save to specific location
node pdf-to-image.js input.pdf -o ./converted-images/

# Then copy to cloud storage
cp ./converted-images/* ~/cloud-drive/pdf-images/
```

## Comparison

### Python vs Node.js

| Feature | Python | Node.js |
|---------|---------|----------|
| Backend | pdf2image + Pillow | pdf-parse + sharp |
| Performance | ⚡ Fast | ⚡ Fast |
| Quality | Excellent | Excellent |
| Dependencies | pip3 install | npm install |
| Compatibility | Linux/Mac/Windows | All platforms |
| Memory Usage | Medium | Low |

**Recommendation:** Use Node.js for best performance.

## Scripts

### pdf-to-image.js (Node.js Backend)
Recommended for best performance and compatibility.

**Usage:**
```bash
node pdf-to-image.js <pdf-file> [options]
```

### pdf_to_image.py (Python Backend)
Alternative backend with pdf2image and Pillow.

**Usage:**
```bash
python3 pdf_to_image.py <pdf-file> [options]
```

## References

- [pdftool Documentation](https://github.com/fisherhhyu/pdftool)
- [pdf2image Documentation](https://pdf2image.readthedocs.io/)
- [Pillow Documentation](https://pillow.readthedocs.io/)
- [sharp Documentation](https://sharp.pixelplumbing.com/)

## License

MIT License

## Credits

- pdftool by fisherhhyu
- OpenClaw community
- PDF2Image and Pillow (Python backend)
- pdf-parse and sharp (Node.js backend)
