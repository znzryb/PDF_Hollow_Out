# 快速开始指南

本指南将帮助您在 5 分钟内开始使用 PDF 挖空工具。

## 第一步：安装

### 1. 确保已安装 Python

```bash
python3 --version
```

如果看到版本号（如 Python 3.9.0），说明已安装。如果没有，请先安装 Python 3.7 或更高版本。

### 2. 安装依赖

进入项目目录，运行：

```bash
cd PDF_hllow_out
pip3 install -r requirements.txt
```

或者使用 pip：

```bash
pip install -r requirements.txt
```

### 3. 测试安装

运行测试脚本确认安装成功：

```bash
python3 test_import.py
```

如果看到"✅ 所有测试通过！"，说明安装成功。

## 第二步：准备 PDF 文件

准备一个您想要挖空的 PDF 文件，例如 `document.pdf`。

可以是：
- 学习笔记
- 教科书章节
- 文章或论文
- 任何包含文字的 PDF

## 第三步：运行工具

### 最简单的使用方式

```bash
python3 main.py document.pdf
```

这将创建一个名为 `document_hollow.pdf` 的文件，其中 30% 的字符被挖空。

### 自定义挖空比例

```bash
# 挖空 50% 的字符（更有挑战性）
python3 main.py document.pdf -p 0.5

# 挖空 20% 的字符（更容易）
python3 main.py document.pdf -p 0.2
```

### 指定输出文件名

```bash
python3 main.py document.pdf -o my_practice.pdf
```

## 常见使用场景

### 制作学习材料

```bash
# 制作三个难度的练习
python3 main.py textbook.pdf -o easy.pdf -p 0.15
python3 main.py textbook.pdf -o medium.pdf -p 0.3
python3 main.py textbook.pdf -o hard.pdf -p 0.5
```

### 语言学习

```bash
# 英语文章填空练习
python3 main.py english_article.pdf -o practice.pdf -p 0.3
```

### 复习材料

```bash
# 使用种子以获得可复现的结果
python3 main.py notes.pdf -o review.pdf -p 0.35 --seed 123
```

## 查看帮助

```bash
python3 main.py --help
```

## 下一步

- 阅读 [README.md](README.md) 了解所有功能
- 查看 [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md) 获取更多示例
- 根据需要调整参数（`-p` 概率，`-r` 比例）

## 故障排除

### 问题：提示找不到 pymupdf

**解决**：运行 `pip3 install pymupdf`

### 问题：提示权限错误

**解决**：使用 `sudo pip3 install -r requirements.txt`（Mac/Linux）或以管理员身份运行命令提示符（Windows）

### 问题：生成的 PDF 没有挖空

**解决**：检查输入 PDF 是否包含可提取的文本（不是扫描图片）

### 问题：python3 命令不存在

**解决**：尝试使用 `python` 代替 `python3`

## 需要帮助？

如果遇到问题，请：
1. 查看 [README.md](README.md) 中的常见问题部分
2. 运行 `python3 test_import.py` 检查安装
3. 在 GitHub 上提交 Issue

---

**恭喜！您已经掌握了基础用法。开始创建您的挖空练习材料吧！** 🎉

