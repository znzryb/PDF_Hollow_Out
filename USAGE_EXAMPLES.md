# 使用示例

本文档提供了 PDF 挖空工具的详细使用示例。

## 快速开始

### 1. 安装依赖

```bash
cd PDF_hllow_out
pip install -r requirements.txt
```

### 2. 基础使用

```bash
# 使用默认参数（30% 挖空概率）
python main.py your_document.pdf
```

输出文件将自动命名为 `your_document_hollow.pdf`

## 常见使用场景

### 场景 1：制作语言学习材料

为语言学习者创建填空练习：

```bash
# 轻度挖空（20%）- 适合初学者
python main.py english_text.pdf -o english_easy.pdf -p 0.2

# 中度挖空（40%）- 适合中级学习者
python main.py english_text.pdf -o english_medium.pdf -p 0.4

# 高度挖空（60%）- 适合高级学习者
python main.py english_text.pdf -o english_hard.pdf -p 0.6
```

### 场景 2：考试复习材料

为考试准备制作复习材料：

```bash
# 重点概念挖空（30%）
python main.py study_notes.pdf -o review_material.pdf -p 0.3

# 使用随机种子保证每次生成相同的题目
python main.py study_notes.pdf -o exam_practice.pdf -p 0.35 --seed 12345
```

### 场景 3：记忆训练

```bash
# 轻度挖空，保留更多上下文
python main.py textbook_chapter.pdf -o memory_practice.pdf -p 0.25 -r 1.5
```

`-r 1.5` 参数使下划线更长，更容易填写。

### 场景 4：批量处理

创建一个简单的批处理脚本：

**Windows (batch file):**
```batch
@echo off
for %%f in (*.pdf) do (
    python main.py "%%f" -o "%%~nf_hollow.pdf" -p 0.3
)
```

**Linux/Mac (shell script):**
```bash
#!/bin/bash
for file in *.pdf; do
    python main.py "$file" -o "${file%.pdf}_hollow.pdf" -p 0.3
done
```

## 参数调优建议

### 挖空概率 (-p)

- **0.1 - 0.2**：轻度挖空，适合保留大部分上下文
- **0.3 - 0.4**：中度挖空，平衡挑战与可读性
- **0.5 - 0.6**：高度挖空，适合高级练习
- **0.7+**：极度挖空，非常具有挑战性

### 下划线比例 (-r)

- **0.8**：较短下划线，更紧凑
- **1.0**：标准长度（默认），与原字符同宽
- **1.2 - 1.5**：较长下划线，更容易手写填写
- **2.0+**：很长的下划线，适合打印后填写

## 高级使用

### 1. 创建多个难度版本

```bash
# 简单版本
python main.py document.pdf -o document_easy.pdf -p 0.15 --seed 100

# 普通版本
python main.py document.pdf -o document_normal.pdf -p 0.3 --seed 100

# 困难版本
python main.py document.pdf -o document_hard.pdf -p 0.5 --seed 100
```

使用相同的种子确保挖空的位置分布一致，只是数量不同。

### 2. 静默模式（用于脚本）

```bash
python main.py document.pdf -q
```

不显示处理信息，适合在自动化脚本中使用。

### 3. 自定义输出路径

```bash
python main.py input.pdf -o /path/to/output/custom_name.pdf
```

## Python 脚本集成

如果你想在自己的 Python 脚本中使用这个工具：

```python
from pdf_hollow.generator import HollowPDFGenerator

# 基础使用
with HollowPDFGenerator('input.pdf', probability=0.3) as generator:
    generator.generate('output.pdf')

# 高级使用
with HollowPDFGenerator(
    'input.pdf',
    probability=0.4,
    ratio=1.2,
    seed=42
) as generator:
    generator.generate('output.pdf', verbose=True)
```

## 故障排除

### 问题：处理大文件时速度很慢

**解决方案**：这是正常的，PDF 处理需要时间。可以使用 `-q` 参数关闭详细输出以稍微提升速度。

### 问题：下划线位置不准确

**解决方案**：这可能是由于 PDF 中的字体信息导致的。尝试调整 `-r` 参数来微调下划线长度。

### 问题：某些字符没有被挖空

**解决方案**：程序会自动跳过空格、换行等特殊字符。这是预期行为。

### 问题：输出的 PDF 文件很大

**解决方案**：这是正常的，因为程序会保留原始 PDF 的所有内容和质量。

## 技巧和最佳实践

1. **先测试小文件**：在处理大型 PDF 之前，先用小文件测试参数
2. **保存原文件**：始终保留原始 PDF 文件作为答案
3. **使用种子**：使用 `--seed` 参数可以为同一文档生成一致的练习题
4. **调整比例**：打印使用时，建议使用 `-r 1.3` 或更高，留出更多书写空间
5. **批量处理**：对于多个文件，编写简单的批处理脚本

## 更多示例

### 学术论文阅读练习

```bash
python main.py research_paper.pdf -o paper_practice.pdf -p 0.25 -r 1.0
```

### 法律文件学习

```bash
python main.py legal_document.pdf -o legal_practice.pdf -p 0.35 --seed 999
```

### 编程教程练习

```bash
python main.py python_tutorial.pdf -o coding_practice.pdf -p 0.3 -r 0.9
```

---

如有更多问题，请参考 [README.md](README.md) 或提交 Issue。

