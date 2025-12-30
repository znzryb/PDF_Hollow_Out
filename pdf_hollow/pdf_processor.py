"""PDF 处理核心模块 - 负责 PDF 的读取、文本提取和生成"""

import fitz  # PyMuPDF
from typing import List, Dict, Tuple


class CharInfo:
    """字符信息类，存储单个字符的详细信息"""
    
    def __init__(self, char: str, x0: float, y0: float, x1: float, y1: float, 
                 font_size: float):
        self.char = char
        self.x0 = x0  # 左边界
        self.y0 = y0  # 上边界
        self.x1 = x1  # 右边界
        self.y1 = y1  # 下边界
        self.width = x1 - x0
        self.height = y1 - y0
        self.font_size = font_size
    
    def __repr__(self):
        return f"CharInfo('{self.char}', x0={self.x0:.2f}, y0={self.y0:.2f}, width={self.width:.2f})"


class PDFProcessor:
    """PDF 处理器，负责提取和处理 PDF 内容"""
    
    def __init__(self, pdf_path: str):
        """
        初始化 PDF 处理器
        
        Args:
            pdf_path: PDF 文件路径
        """
        self.pdf_path = pdf_path
        self.doc = fitz.open(pdf_path)
        self.total_pages = len(self.doc)
    
    def extract_chars_from_page(self, page_num: int) -> List[CharInfo]:
        """
        从指定页面提取所有字符及其位置信息
        
        Args:
            page_num: 页码（从 0 开始）
        
        Returns:
            字符信息列表
        """
        page = self.doc[page_num]
        chars = []
        
        # 使用 dict 模式获取详细的文本信息
        blocks = page.get_text("dict")["blocks"]
        
        for block in blocks:
            # 只处理文本块
            if block.get("type") == 0:  # 0 表示文本块
                for line in block.get("lines", []):
                    for span in line.get("spans", []):
                        text = span.get("text", "")
                        font_size = span.get("size", 12)
                        
                        # 获取每个字符的边界框
                        span_bbox = span.get("bbox", [0, 0, 0, 0])
                        char_count = len(text)
                        
                        if char_count > 0:
                            # 估算每个字符的宽度
                            total_width = span_bbox[2] - span_bbox[0]
                            char_width = total_width / char_count
                            
                            for i, char in enumerate(text):
                                x0 = span_bbox[0] + i * char_width
                                x1 = x0 + char_width
                                y0 = span_bbox[1]
                                y1 = span_bbox[3]
                                
                                char_info = CharInfo(char, x0, y0, x1, y1, font_size)
                                chars.append(char_info)
        
        return chars
    
    def extract_all_chars(self) -> Dict[int, List[CharInfo]]:
        """
        提取所有页面的字符信息
        
        Returns:
            字典，键为页码，值为该页的字符信息列表
        """
        all_chars = {}
        for page_num in range(self.total_pages):
            all_chars[page_num] = self.extract_chars_from_page(page_num)
        return all_chars
    
    def draw_underline(self, page_num: int, char_info: CharInfo, ratio: float = 1.0):
        """
        在指定字符位置绘制下划线并覆盖原字符
        
        Args:
            page_num: 页码
            char_info: 字符信息
            ratio: 下划线长度比例
        """
        page = self.doc[page_num]
        
        # 用白色矩形覆盖原字符
        rect = fitz.Rect(char_info.x0, char_info.y0, char_info.x1, char_info.y1)
        page.draw_rect(rect, color=None, fill=(1, 1, 1))  # 白色填充
        
        # 计算下划线位置（字符底部）
        underline_y = char_info.y1 - char_info.height * 0.1  # 稍微向上偏移一点
        underline_start = fitz.Point(char_info.x0, underline_y)
        underline_end = fitz.Point(char_info.x0 + char_info.width * ratio, underline_y)
        
        # 绘制下划线
        page.draw_line(underline_start, underline_end, color=(0, 0, 0), width=0.5)
    
    def save(self, output_path: str):
        """
        保存修改后的 PDF
        
        Args:
            output_path: 输出文件路径
        """
        self.doc.save(output_path)
        print(f"PDF 已保存到: {output_path}")
    
    def close(self):
        """关闭 PDF 文档"""
        if self.doc:
            self.doc.close()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

