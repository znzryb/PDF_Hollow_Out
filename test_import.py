#!/usr/bin/env python3
"""测试导入是否正常工作"""

import sys

def test_imports():
    """测试所有模块是否可以正常导入"""
    print("测试 PDF 挖空工具模块导入...")
    
    try:
        print("  ✓ 导入 pdf_hollow 包...")
        import pdf_hollow
        print(f"    版本: {pdf_hollow.__version__}")
        
        print("  ✓ 导入 pdf_processor 模块...")
        from pdf_hollow.pdf_processor import PDFProcessor, CharInfo
        
        print("  ✓ 导入 hollow_engine 模块...")
        from pdf_hollow.hollow_engine import HollowEngine
        
        print("  ✓ 导入 generator 模块...")
        from pdf_hollow.generator import HollowPDFGenerator
        
        print("  ✓ 导入 cli 模块...")
        from pdf_hollow.cli import main
        
        print("\n✅ 所有模块导入成功！")
        return True
        
    except ImportError as e:
        print(f"\n❌ 导入失败: {e}")
        print("\n请确保已安装依赖:")
        print("  pip install -r requirements.txt")
        return False

def test_dependencies():
    """测试依赖库是否已安装"""
    print("\n测试依赖库...")
    
    try:
        print("  ✓ 检查 PyMuPDF (fitz)...")
        import fitz
        print(f"    版本: {fitz.version}")
        
        print("\n✅ 所有依赖已安装！")
        return True
        
    except ImportError as e:
        print(f"\n❌ 依赖缺失: {e}")
        print("\n请运行以下命令安装依赖:")
        print("  pip install -r requirements.txt")
        return False

def test_help():
    """测试命令行帮助是否正常"""
    print("\n测试命令行界面...")
    
    try:
        from pdf_hollow.cli import create_parser
        parser = create_parser()
        
        print("  ✓ 命令行解析器创建成功")
        print("\n可用的命令行参数:")
        parser.print_help()
        
        return True
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        return False

if __name__ == '__main__':
    print("=" * 60)
    print("PDF 挖空工具 - 模块测试")
    print("=" * 60)
    print()
    
    success = True
    
    # 测试导入
    if not test_imports():
        success = False
    
    # 测试依赖
    if not test_dependencies():
        success = False
    
    # 测试帮助
    if success:
        test_help()
    
    print()
    print("=" * 60)
    
    if success:
        print("✅ 所有测试通过！工具已准备就绪。")
        print("\n使用方法:")
        print("  python main.py input.pdf")
        print("\n查看更多帮助:")
        print("  python main.py --help")
        sys.exit(0)
    else:
        print("❌ 测试未通过，请检查上述错误信息。")
        sys.exit(1)

