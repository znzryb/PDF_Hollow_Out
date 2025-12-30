"""PDF 生成器模块 - 整合 PDF 处理和挖空算法，生成最终的挖空 PDF"""

from .pdf_processor import PDFProcessor
from .hollow_engine import HollowEngine


class HollowPDFGenerator:
    """挖空 PDF 生成器"""
    
    def __init__(self, input_path: str, probability: float = 0.3, 
                 ratio: float = 1.0, seed: int = None):
        """
        初始化生成器
        
        Args:
            input_path: 输入 PDF 路径
            probability: 挖空概率
            ratio: 下划线长度比例
            seed: 随机种子
        """
        self.input_path = input_path
        self.processor = PDFProcessor(input_path)
        self.engine = HollowEngine(probability, ratio, seed)
        self.stats = {
            'total_pages': self.processor.total_pages,
            'total_chars': 0,
            'hollow_chars': 0
        }
    
    def generate(self, output_path: str, verbose: bool = True):
        """
        生成挖空 PDF
        
        Args:
            output_path: 输出 PDF 路径
            verbose: 是否显示详细信息
        """
        if verbose:
            print(f"正在处理 PDF: {self.input_path}")
            print(f"总页数: {self.processor.total_pages}")
            print(f"挖空概率: {self.engine.probability * 100:.1f}%")
            print(f"下划线长度比例: {self.engine.ratio}")
            print()
        
        # 提取所有页面的字符
        all_chars = self.processor.extract_all_chars()
        
        # 处理每一页
        for page_num in range(self.processor.total_pages):
            chars = all_chars[page_num]
            
            if verbose:
                print(f"处理第 {page_num + 1}/{self.processor.total_pages} 页 (字符数: {len(chars)})")
            
            # 选择需要挖空的字符
            hollow_indices = self.engine.select_chars_to_hollow(chars)
            
            # 统计
            self.stats['total_chars'] += len(chars)
            self.stats['hollow_chars'] += len(hollow_indices)
            
            # 在 PDF 上绘制下划线
            for idx in hollow_indices:
                char_info = chars[idx]
                self.processor.draw_underline(
                    page_num, 
                    char_info, 
                    self.engine.get_underline_ratio()
                )
        
        # 保存结果
        self.processor.save(output_path)
        
        if verbose:
            print()
            self._print_stats()
    
    def _print_stats(self):
        """打印统计信息"""
        print("=" * 50)
        print("处理完成！统计信息：")
        print(f"  总页数: {self.stats['total_pages']}")
        print(f"  总字符数: {self.stats['total_chars']}")
        print(f"  挖空字符数: {self.stats['hollow_chars']}")
        print(f"  保留字符数: {self.stats['total_chars'] - self.stats['hollow_chars']}")
        
        if self.stats['total_chars'] > 0:
            actual_rate = self.stats['hollow_chars'] / self.stats['total_chars'] * 100
            print(f"  实际挖空率: {actual_rate:.2f}%")
        
        print("=" * 50)
    
    def close(self):
        """关闭资源"""
        self.processor.close()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

