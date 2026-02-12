#!/usr/bin/env python3
"""
PDF幻灯片拼接工具
将PDF的每一页转换为图片，然后纵向拼接成一张长图片
"""

import sys
import os
from pathlib import Path
from typing import List, Tuple
import argparse

try:
    from pdf2image import convert_from_path
    from PIL import Image
except ImportError:
    print("错误: 缺少必要的依赖包")
    print("请运行以下命令安装:")
    print("  pip install pdf2image pillow")
    print("\n如果是Mac系统，还需要安装poppler:")
    print("  brew install poppler")
    sys.exit(1)


def pdf_to_images(pdf_path: str, dpi: int = 150) -> List[Image.Image]:
    """
    将PDF转换为图片列表
    
    Args:
        pdf_path: PDF文件路径
        dpi: 转换分辨率，默认150
    
    Returns:
        图片列表
    """
    print(f"📄 正在读取PDF: {pdf_path}")
    
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF文件不存在: {pdf_path}")
    
    try:
        images = convert_from_path(pdf_path, dpi=dpi)
        print(f"✅ 成功读取 {len(images)} 页")
        return images
    except Exception as e:
        raise RuntimeError(f"PDF转换失败: {str(e)}")


def stitch_images(images: List[Image.Image], spacing: int = 10, bg_color: Tuple[int, int, int] = (255, 255, 255)) -> Image.Image:
    """
    将图片纵向拼接成一张长图片
    
    Args:
        images: 图片列表
        spacing: 图片之间的间距（像素）
        bg_color: 背景颜色（RGB）
    
    Returns:
        拼接后的图片
    """
    if not images:
        raise ValueError("图片列表为空")
    
    print(f"🖼️ 正在拼接 {len(images)} 张图片...")
    
    # 获取所有图片的宽度和高度
    width = images[0].width
    heights = [img.height for img in images]
    
    # 计算总高度（加上间距）
    total_height = sum(heights) + spacing * (len(images) - 1)
    
    print(f"  - 宽度: {width}px")
    print(f"  - 总高度: {total_height}px")
    print(f"  - 图片间距: {spacing}px")
    
    # 创建新图片
    stitched = Image.new('RGB', (width, total_height), bg_color)
    
    # 拼接图片
    y_offset = 0
    for i, img in enumerate(images):
        # 转换为RGB（处理RGBA等格式）
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        stitched.paste(img, (0, y_offset))
        y_offset += img.height + spacing
        
        # 进度提示
        if (i + 1) % max(1, len(images) // 10) == 0 or i == len(images) - 1:
            print(f"  - 进度: {i + 1}/{len(images)}")
    
    return stitched


def main():
    parser = argparse.ArgumentParser(
        description='将PDF幻灯片拼接成一张长图片',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
示例:
  python pdf_to_image.py input.pdf
  python pdf_to_image.py input.pdf -o output.png -d 200 -s 5
        '''
    )
    
    parser.add_argument('pdf_file', help='输入PDF文件路径')
    parser.add_argument('-o', '--output', help='输出图片路径（默认: input_stitched.png）')
    parser.add_argument('-d', '--dpi', type=int, default=150, help='转换DPI（默认: 150，越高质量越好但文件越大）')
    parser.add_argument('-s', '--spacing', type=int, default=10, help='图片间距（像素，默认: 10）')
    
    args = parser.parse_args()
    
    # 确定输出路径
    if args.output:
        output_path = args.output
    else:
        input_path = Path(args.pdf_file)
        output_path = input_path.parent / f"{input_path.stem}_stitched.png"
    
    try:
        # 转换PDF为图片
        images = pdf_to_images(args.pdf_file, dpi=args.dpi)
        
        # 拼接图片
        stitched_image = stitch_images(images, spacing=args.spacing)
        
        # 保存结果
        print(f"\n💾 正在保存图片到: {output_path}")
        stitched_image.save(output_path, quality=95)
        
        # 获取文件大小
        file_size_mb = os.path.getsize(output_path) / (1024 * 1024)
        print(f"✨ 完成! 图片大小: {file_size_mb:.2f} MB")
        print(f"📍 输出路径: {os.path.abspath(output_path)}")
        
    except Exception as e:
        print(f"❌ 错误: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
