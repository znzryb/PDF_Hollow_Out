"""挖空引擎模块 - 负责实现字符级随机挖空算法"""

import random
from typing import List, Set
from .pdf_processor import CharInfo


class HollowEngine:
    """挖空引擎，负责决定哪些字符需要被挖空"""
    
    def __init__(self, probability: float = 0.3, ratio: float = 1.0, seed: int = None):
        """
        初始化挖空引擎
        
        Args:
            probability: 挖空概率，范围 [0, 1]
            ratio: 下划线长度比例，相对于原字符宽度
            seed: 随机种子，用于复现结果（可选）
        """
        if not 0 <= probability <= 1:
            raise ValueError("挖空概率必须在 0 到 1 之间")
        
        if ratio <= 0:
            raise ValueError("下划线长度比例必须大于 0")
        
        self.probability = probability
        self.ratio = ratio
        
        if seed is not None:
            random.seed(seed)
    
    @staticmethod
    def should_skip_char(char: str) -> bool:
        """
        判断字符是否应该跳过（不挖空）
        
        Args:
            char: 待判断的字符
        
        Returns:
            如果应该跳过则返回 True
        """
        # 跳过空白字符、换行、标点符号等
        skip_chars = {' ', '\n', '\t', '\r', '\xa0'}  # 常见空白字符
        
        # 如果是纯空白字符，跳过
        if char in skip_chars or char.isspace():
            return True
        
        return False
    
    def select_chars_to_hollow(self, chars: List[CharInfo]) -> Set[int]:
        """
        从字符列表中随机选择需要挖空的字符
        
        Args:
            chars: 字符信息列表
        
        Returns:
            需要挖空的字符索引集合
        """
        hollow_indices = set()
        
        for i, char_info in enumerate(chars):
            # 跳过不应该挖空的字符
            if self.should_skip_char(char_info.char):
                continue
            
            # 根据概率决定是否挖空
            if random.random() < self.probability:
                hollow_indices.add(i)
        
        return hollow_indices
    
    def get_underline_ratio(self) -> float:
        """
        获取下划线长度比例
        
        Returns:
            下划线长度比例
        """
        return self.ratio
    
    def get_stats(self, total_chars: int, hollow_chars: int) -> dict:
        """
        获取挖空统计信息
        
        Args:
            total_chars: 总字符数
            hollow_chars: 挖空字符数
        
        Returns:
            统计信息字典
        """
        actual_rate = hollow_chars / total_chars if total_chars > 0 else 0
        
        return {
            'total_chars': total_chars,
            'hollow_chars': hollow_chars,
            'skipped_chars': total_chars - hollow_chars,
            'expected_probability': self.probability,
            'actual_probability': actual_rate
        }

