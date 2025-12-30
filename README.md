# PDF 挖空工具

一个简单易用的 PDF 挖空工具，可以随机将 PDF 文件中的字符替换为下划线，用于制作练习材料、测试文档等。

## 功能特点

- ✅ **字符级随机挖空**：按字符随机决定是否挖空
- ✅ **可调节概率**：自由设置挖空概率（0-1）
- ✅ **智能下划线**：下划线长度与原字符成比例
- ✅ **保持格式**：保留原 PDF 的页面布局、图片和格式
- ✅ **命令行工具**：简单易用的命令行界面
- ✅ **可复现结果**：支持随机种子以复现相同的挖空结果

## 安装

### 环境要求

- Python 3.7 或更高版本
- pip 包管理器

### 安装依赖

```bash
pip install -r requirements.txt
```

或直接安装 PyMuPDF：

```bash
pip install pymupdf
```

## 使用方法

### 基础用法

最简单的使用方式，使用默认的 30% 挖空概率：

```bash
python main.py input.pdf
```

这将生成 `input_hollow.pdf` 文件。

### 自定义输出路径

```bash
python main.py input.pdf -o output.pdf
```

### 调整挖空概率

设置 50% 的挖空概率：

```bash
python main.py input.pdf -p 0.5
```

### 调整下划线长度

设置下划线长度为原字符宽度的 1.2 倍：

```bash
python main.py input.pdf -r 1.2
```

### 使用随机种子

使用相同的随机种子可以复现相同的挖空结果：

```bash
python main.py input.pdf --seed 42
```

### 静默模式

不显示处理过程信息：

```bash
python main.py input.pdf -q
```

### 组合使用

```bash
python main.py input.pdf -o output.pdf -p 0.4 -r 1.2 --seed 42
```

## 命令行参数

```
positional arguments:
  input                 输入 PDF 文件路径

optional arguments:
  -h, --help            显示帮助信息
  -o OUTPUT, --output OUTPUT
                        输出 PDF 文件路径（默认：输入文件名_hollow.pdf）
  -p PROBABILITY, --probability PROBABILITY
                        挖空概率，范围 0-1（默认：0.3）
  -r RATIO, --ratio RATIO
                        下划线长度比例，相对于原字符宽度（默认：1.0）
  --seed SEED           随机种子，用于复现结果（可选）
  -q, --quiet           静默模式，不显示处理过程
```

## 工作原理

1. **读取 PDF**：使用 PyMuPDF 库读取输入的 PDF 文件
2. **提取字符**：提取每个字符的文本内容和位置信息（坐标、宽度、高度）
3. **随机选择**：根据设定的概率，随机决定每个字符是否挖空
4. **绘制下划线**：
   - 用白色矩形覆盖需要挖空的字符
   - 在字符底部绘制下划线（长度与原字符成比例）
5. **保存结果**：生成新的 PDF 文件

## 项目结构

```
PDF_hllow_out/
├── requirements.txt          # 依赖管理
├── README.md                 # 使用说明（本文件）
├── pdf_hollow/               # 主程序包
│   ├── __init__.py          # 包初始化
│   ├── pdf_processor.py     # PDF 处理核心逻辑
│   ├── hollow_engine.py     # 挖空算法实现
│   ├── generator.py         # PDF 生成器
│   └── cli.py               # 命令行界面
└── main.py                   # 程序入口
```

## 示例

假设你有一个学习材料 PDF，想要制作填空练习：

```bash
# 制作 30% 挖空的练习版本
python main.py study_material.pdf -o practice.pdf

# 制作 50% 挖空的进阶版本
python main.py study_material.pdf -o practice_hard.pdf -p 0.5

# 制作 10% 挖空的简单版本
python main.py study_material.pdf -o practice_easy.pdf -p 0.1
```

## 注意事项

1. **字符识别**：工具会自动跳过空格、换行等空白字符
2. **文件覆盖**：程序会检查并阻止输出文件覆盖输入文件
3. **格式保留**：原 PDF 的图片、表格等非文本内容会完整保留
4. **中文支持**：完全支持中文及其他 Unicode 字符

## 常见问题

### Q: 下划线长度如何计算？

A: 下划线长度 = 原字符宽度 × 比例系数（默认 1.0）。可以通过 `-r` 参数调整。

### Q: 如何复现相同的挖空结果？

A: 使用 `--seed` 参数指定相同的随机种子即可。

### Q: 可以挖空特定的字符吗？

A: 当前版本是随机挖空，不支持指定特定字符。如有需要，可以修改 `hollow_engine.py` 中的逻辑。

### Q: 为什么实际挖空率与设定的概率不完全一致？

A: 因为空格、换行等字符会被自动跳过，所以实际挖空率会略低于设定概率。程序会在处理完成后显示实际挖空率。

## 技术栈

- **Python 3.7+**：主要开发语言
- **PyMuPDF (fitz)**：PDF 处理库
- **argparse**：命令行参数解析

## 许可证

本项目采用 MIT 许可证。

## 贡献

欢迎提交 Issue 和 Pull Request！

## 作者

开发者：[您的名字]

## 更新日志

### v1.0.0 (2025-12-30)

- 初始版本发布
- 支持字符级随机挖空
- 支持自定义挖空概率和下划线长度比例
- 命令行界面实现

# PDF_Hollow_Out
