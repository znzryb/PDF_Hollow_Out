"""命令行界面模块"""

import argparse
import os
import sys
from .generator import HollowPDFGenerator


def validate_probability(value: str) -> float:
    """验证概率参数"""
    try:
        prob = float(value)
        if not 0 <= prob <= 1:
            raise argparse.ArgumentTypeError("概率必须在 0 到 1 之间")
        return prob
    except ValueError:
        raise argparse.ArgumentTypeError("概率必须是一个数字")


def validate_ratio(value: str) -> float:
    """验证比例参数"""
    try:
        ratio = float(value)
        if ratio <= 0:
            raise argparse.ArgumentTypeError("比例必须大于 0")
        return ratio
    except ValueError:
        raise argparse.ArgumentTypeError("比例必须是一个数字")


def create_parser() -> argparse.ArgumentParser:
    """创建命令行参数解析器"""
    parser = argparse.ArgumentParser(
        description='PDF 挖空工具 - 随机将 PDF 中的字符替换为下划线',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 基础用法（默认 30% 挖空概率）
  python main.py input.pdf

  # 指定输出路径和挖空概率
  python main.py input.pdf -o output.pdf -p 0.5

  # 调整下划线长度比例
  python main.py input.pdf -p 0.4 -r 1.2

  # 使用随机种子以复现结果
  python main.py input.pdf -p 0.5 --seed 42
        """
    )
    
    # 必需参数
    parser.add_argument(
        'input',
        help='输入 PDF 文件路径'
    )
    
    # 可选参数
    parser.add_argument(
        '-o', '--output',
        help='输出 PDF 文件路径（默认：输入文件名_hollow.pdf）'
    )
    
    parser.add_argument(
        '-p', '--probability',
        type=validate_probability,
        default=0.3,
        help='挖空概率，范围 0-1（默认：0.3）'
    )
    
    parser.add_argument(
        '-r', '--ratio',
        type=validate_ratio,
        default=1.0,
        help='下划线长度比例，相对于原字符宽度（默认：1.0）'
    )
    
    parser.add_argument(
        '--seed',
        type=int,
        help='随机种子，用于复现结果（可选）'
    )
    
    parser.add_argument(
        '-q', '--quiet',
        action='store_true',
        help='静默模式，不显示处理过程'
    )
    
    return parser


def main(args=None):
    """主函数"""
    parser = create_parser()
    args = parser.parse_args(args)
    
    # 检查输入文件是否存在
    if not os.path.exists(args.input):
        print(f"错误：输入文件不存在: {args.input}", file=sys.stderr)
        return 1
    
    # 检查是否是 PDF 文件
    if not args.input.lower().endswith('.pdf'):
        print(f"警告：输入文件可能不是 PDF 文件: {args.input}", file=sys.stderr)
    
    # 确定输出路径
    if args.output:
        output_path = args.output
    else:
        # 自动生成输出文件名
        base_name = os.path.splitext(args.input)[0]
        output_path = f"{base_name}_hollow.pdf"
    
    # 检查输出文件是否会覆盖输入文件
    if os.path.abspath(args.input) == os.path.abspath(output_path):
        print("错误：输出文件不能与输入文件相同", file=sys.stderr)
        return 1
    
    # 生成挖空 PDF
    try:
        with HollowPDFGenerator(
            args.input,
            probability=args.probability,
            ratio=args.ratio,
            seed=args.seed
        ) as generator:
            generator.generate(output_path, verbose=not args.quiet)
        
        return 0
    
    except Exception as e:
        print(f"错误：处理 PDF 时发生异常: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())

