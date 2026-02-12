#!/usr/bin/env node

/**
 * PDF幻灯片拼接工具 (Node.js版本)
 * 将PDF的每一页转换为图片，然后纵向拼接成一张长图片
 */

const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');

// 检查依赖
function checkDependencies() {
  try {
    require('pdf-parse');
    require('sharp');
  } catch (e) {
    console.error('❌ 错误: 缺少必要的依赖包');
    console.error('请运行以下命令安装:');
    console.error('  npm install pdf-parse sharp');
    process.exit(1);
  }
}

/**
 * 使用Python脚本转换PDF（推荐方式）
 */
async function convertPdfWithPython(pdfPath, outputPath, dpi = 150, spacing = 10) {
  return new Promise((resolve, reject) => {
    const pythonScript = path.join(__dirname, 'pdf_to_image.py');
    
    if (!fs.existsSync(pythonScript)) {
      reject(new Error('pdf_to_image.py not found'));
      return;
    }
    
    const args = [pythonScript, pdfPath, '-o', outputPath, '-d', dpi.toString(), '-s', spacing.toString()];
    const python = spawn('python3', args);
    
    let stdout = '';
    let stderr = '';
    
    python.stdout.on('data', (data) => {
      stdout += data.toString();
      process.stdout.write(data);
    });
    
    python.stderr.on('data', (data) => {
      stderr += data.toString();
      process.stderr.write(data);
    });
    
    python.on('close', (code) => {
      if (code === 0) {
        resolve(outputPath);
      } else {
        reject(new Error(`Python script failed with code ${code}: ${stderr}`));
      }
    });
  });
}

/**
 * 快速使用指南
 */
function printUsage() {
  console.log(`
📖 PDF幻灯片拼接工具

✨ 快速使用:
  node pdf-to-image.js <pdf文件> [选项]

📋 选项:
  -o, --output <路径>    输出图片路径 (默认: input_stitched.png)
  -d, --dpi <数字>       转换DPI (默认: 150)
  -s, --spacing <数字>   图片间距像素 (默认: 10)

💡 示例:
  node pdf-to-image.js input.pdf
  node pdf-to-image.js input.pdf -o output.png -d 200 -s 5

⚠️  注意: 此工具需要Python环境和以下Python包:
  - pdf2image
  - Pillow
  - poppler (Mac: brew install poppler)
  `);
}

// 主程序
async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args[0] === '-h' || args[0] === '--help') {
    printUsage();
    process.exit(0);
  }
  
  const pdfPath = args[0];
  let outputPath = `${path.basename(pdfPath, path.extname(pdfPath))}_stitched.png`;
  let dpi = 150;
  let spacing = 10;
  
  // 解析参数
  for (let i = 1; i < args.length; i++) {
    if ((args[i] === '-o' || args[i] === '--output') && args[i + 1]) {
      outputPath = args[++i];
    } else if ((args[i] === '-d' || args[i] === '--dpi') && args[i + 1]) {
      dpi = parseInt(args[++i]);
    } else if ((args[i] === '-s' || args[i] === '--spacing') && args[i + 1]) {
      spacing = parseInt(args[++i]);
    }
  }
  
  try {
    console.log('🚀 启动PDF拼接...\n');
    await convertPdfWithPython(pdfPath, outputPath, dpi, spacing);
  } catch (error) {
    console.error('\n❌ 错误:', error.message);
    process.exit(1);
  }
}

main();
