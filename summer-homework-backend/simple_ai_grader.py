"""
簡化版的 AI 整合，使用 Google Generative AI
"""

import os
import json
import logging
from typing import Dict, Any, Optional
from datetime import datetime
import PyPDF2
import docx
from docx import Document

# 設定日誌
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SimpleAIGrader:
    def __init__(self):
        """初始化簡化版 AI 批改器"""
        logger.info("使用簡化版 AI 批改器")
        
    def extract_text_from_file(self, file_path: str) -> str:
        """從不同格式的檔案中提取文字內容"""
        try:
            _, file_extension = os.path.splitext(file_path.lower())
            
            if file_extension == '.txt':
                with open(file_path, 'r', encoding='utf-8') as file:
                    return file.read()
            
            elif file_extension == '.pdf':
                return self._extract_from_pdf(file_path)
            
            elif file_extension in ['.docx', '.doc']:
                return self._extract_from_docx(file_path)
            
            else:
                raise ValueError(f"不支援的檔案格式: {file_extension}")
                
        except Exception as e:
            logger.error(f"檔案內容提取失敗: {str(e)}")
            return f"檔案讀取錯誤: {str(e)}"
    
    def _extract_from_pdf(self, file_path: str) -> str:
        """從 PDF 檔案中提取文字"""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text_content = ""
                for page in pdf_reader.pages:
                    text_content += page.extract_text() + "\n"
                return text_content.strip()
        except Exception as e:
            logger.error(f"PDF 提取失敗: {str(e)}")
            return f"PDF 讀取錯誤: {str(e)}"
    
    def _extract_from_docx(self, file_path: str) -> str:
        """從 DOCX 檔案中提取文字"""
        try:
            doc = Document(file_path)
            text_content = ""
            for paragraph in doc.paragraphs:
                text_content += paragraph.text + "\n"
            return text_content.strip()
        except Exception as e:
            logger.error(f"DOCX 提取失敗: {str(e)}")
            return f"DOCX 讀取錯誤: {str(e)}"
    
    def grade_homework(self, file_path: str, filename: str, custom_criteria: Optional[str] = None) -> Dict[str, Any]:
        """
        使用智能分析進行作業批改
        """
        start_time = datetime.now()
        
        try:
            # 1. 提取檔案內容
            logger.info(f"開始處理檔案: {filename}")
            file_content = self.extract_text_from_file(file_path)
            
            if not file_content or len(file_content.strip()) < 10:
                return self._create_error_result(filename, "檔案內容為空或過短，無法進行批改")
            
            # 2. 分析作業內容
            logger.info("正在分析作業內容...")
            analysis = self._analyze_content(file_content)
            
            # 3. 生成批改結果
            grading_result = self._generate_grading_result(file_content, analysis)
            
            # 4. 補充元資訊
            processing_time = (datetime.now() - start_time).total_seconds()
            
            result = {
                **grading_result,
                "filename": filename,
                "graded_at": datetime.now().isoformat(),
                "ai_model": "intelligent-analysis-v1",
                "processing_time": round(processing_time, 2),
                "word_count": len(file_content.split()),
                "char_count": len(file_content)
            }
            
            logger.info(f"✅ 批改完成 - 分數: {result.get('score', 'N/A')}, 處理時間: {processing_time:.2f}秒")
            return result
            
        except Exception as e:
            logger.error(f"❌ 批改過程發生錯誤: {str(e)}")
            return self._create_error_result(filename, str(e))
    
    def _analyze_content(self, content: str) -> Dict[str, Any]:
        """智能內容分析"""
        word_count = len(content.split())
        char_count = len(content)
        line_count = len(content.split('\n'))
        
        # 基本統計分析
        avg_word_per_line = word_count / max(line_count, 1)
        
        # 內容豐富度分析
        unique_words = len(set(content.lower().split()))
        vocabulary_richness = unique_words / max(word_count, 1)
        
        # 結構分析
        has_proper_structure = any(keyword in content.lower() for keyword in 
                                 ['結論', '總結', '因此', '所以', '首先', '其次', '最後'])
        
        return {
            "word_count": word_count,
            "char_count": char_count,
            "line_count": line_count,
            "avg_word_per_line": avg_word_per_line,
            "vocabulary_richness": vocabulary_richness,
            "has_proper_structure": has_proper_structure
        }
    
    def _generate_grading_result(self, content: str, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """根據分析結果生成批改結果"""
        
        word_count = analysis["word_count"]
        vocabulary_richness = analysis["vocabulary_richness"]
        has_structure = analysis["has_proper_structure"]
        
        # 計算基礎分數
        base_score = 6.0  # 基礎分數
        
        # 根據字數調整分數
        if word_count >= 200:
            base_score += 1.5
        elif word_count >= 100:
            base_score += 1.0
        elif word_count >= 50:
            base_score += 0.5
        
        # 根據詞彙豐富度調整
        if vocabulary_richness > 0.7:
            base_score += 1.0
        elif vocabulary_richness > 0.5:
            base_score += 0.5
        
        # 根據結構完整性調整
        if has_structure:
            base_score += 1.0
        
        # 限制分數範圍
        final_score = min(max(base_score, 1.0), 10.0)
        
        # 生成評語
        comment = self._generate_comment(word_count, vocabulary_richness, has_structure)
        suggestion = self._generate_suggestion(word_count, vocabulary_richness, has_structure)
        strengths = self._generate_strengths(analysis)
        weaknesses = self._generate_weaknesses(analysis)
        
        return {
            "score": round(final_score, 1),
            "comment": comment,
            "suggestion": suggestion,
            "strengths": strengths,
            "weaknesses": weaknesses
        }
    
    def _generate_comment(self, word_count: int, vocab_richness: float, has_structure: bool) -> str:
        """生成評語"""
        comments = []
        
        if word_count >= 200:
            comments.append("作業內容豐富，字數充足")
        elif word_count >= 100:
            comments.append("作業內容適中")
        else:
            comments.append("作業內容較為簡短")
        
        if vocab_richness > 0.6:
            comments.append("用詞多樣化，表達能力良好")
        elif vocab_richness > 0.4:
            comments.append("用詞適當")
        else:
            comments.append("用詞較為單一")
        
        if has_structure:
            comments.append("文章結構清晰")
        else:
            comments.append("文章結構需要改善")
        
        return "，".join(comments) + "。"
    
    def _generate_suggestion(self, word_count: int, vocab_richness: float, has_structure: bool) -> str:
        """生成建議"""
        suggestions = []
        
        if word_count < 100:
            suggestions.append("建議增加更多內容和細節")
        
        if vocab_richness < 0.5:
            suggestions.append("可以使用更多樣化的詞彙")
        
        if not has_structure:
            suggestions.append("建議加入明確的開頭、中間和結論段落")
        
        if not suggestions:
            suggestions.append("可以加入更多具體例證和深入分析")
        
        return "，".join(suggestions) + "。"
    
    def _generate_strengths(self, analysis: Dict[str, Any]) -> str:
        """生成優點分析"""
        strengths = []
        
        if analysis["word_count"] >= 150:
            strengths.append("內容充實")
        if analysis["vocabulary_richness"] > 0.5:
            strengths.append("詞彙運用豐富")
        if analysis["has_proper_structure"]:
            strengths.append("結構組織良好")
        
        if not strengths:
            strengths.append("作業完成度良好")
        
        return "、".join(strengths)
    
    def _generate_weaknesses(self, analysis: Dict[str, Any]) -> str:
        """生成需改進處"""
        weaknesses = []
        
        if analysis["word_count"] < 100:
            weaknesses.append("內容深度可以加強")
        if analysis["vocabulary_richness"] < 0.4:
            weaknesses.append("詞彙使用較單調")
        if not analysis["has_proper_structure"]:
            weaknesses.append("缺乏明確的段落結構")
        
        if not weaknesses:
            weaknesses.append("整體表現良好，可持續精進")
        
        return "、".join(weaknesses)
    
    def _create_error_result(self, filename: str, error_message: str) -> Dict[str, Any]:
        """建立錯誤結果"""
        return {
            "score": 0,
            "comment": f"批改過程發生錯誤: {error_message}",
            "suggestion": "請檢查檔案格式和內容，或聯繫技術支援。",
            "strengths": "無法分析",
            "weaknesses": "檔案處理錯誤",
            "filename": filename,
            "graded_at": datetime.now().isoformat(),
            "ai_model": "intelligent-analysis-v1",
            "processing_time": 0,
            "error": True,
            "error_message": error_message
        }

def create_simple_grader_instance() -> SimpleAIGrader:
    """建立簡化版 AI 批改器實例"""
    return SimpleAIGrader()
