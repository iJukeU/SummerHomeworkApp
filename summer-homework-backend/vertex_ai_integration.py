"""
Vertex AI 整合模組
使用 Google Cloud Vertex AI 的 Gemini 模型進行作業批改
"""

import os
import json
import logging
from typing import Dict, Any, Optional
from datetime import datetime
from google.cloud import aiplatform
from google.auth import default
import PyPDF2
import docx
from docx import Document

# 設定日誌
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class VertexAIGrader:
    def __init__(self, project_id: str, location: str, model_id: str = "gemini-1.5-pro"):
        """初始化 Vertex AI 連接"""
        self.project_id = project_id
        self.location = location
        self.model_id = model_id
        self.client = None
        
        try:
            # 初始化 Vertex AI
            aiplatform.init(project=project_id, location=location)
            logger.info(f"✅ Vertex AI 初始化成功 - 專案: {project_id}, 區域: {location}")
        except Exception as e:
            logger.error(f"❌ Vertex AI 初始化失敗: {str(e)}")
            raise
    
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
    
    def create_grading_prompt(self, file_content: str, custom_criteria: Optional[str] = None) -> str:
        """建立批改作業的 prompt"""
        default_criteria = """
        請以專業教師的角度批改以下學生作業，並根據以下標準進行評分：

        評分標準：
        1. 內容完整性與正確性 (30%)
        2. 邏輯結構與組織 (25%)  
        3. 語言表達與文字品質 (25%)
        4. 創新思考與深度分析 (20%)

        評分範圍：1-10分 (1分最低，10分最高)
        """
        
        criteria = custom_criteria if custom_criteria else default_criteria
        
        prompt = f"""
        {criteria}

        學生作業內容：
        \"\"\"
        {file_content}
        \"\"\"

        請以JSON格式回應，必須包含以下欄位：
        {{
            "score": 分數 (1-10的數字),
            "comment": "具體評語 (50-150字)",
            "suggestion": "改進建議 (50-150字)",
            "strengths": "優點分析 (30-100字)",
            "weaknesses": "需改進處 (30-100字)"
        }}

        請確保回應是有效的JSON格式，不要包含其他文字。
        """
        return prompt
    
    def grade_homework(self, file_path: str, filename: str, custom_criteria: Optional[str] = None) -> Dict[str, Any]:
        """
        使用 Vertex AI 批改作業
        """
        start_time = datetime.now()
        
        try:
            # 1. 提取檔案內容
            logger.info(f"開始處理檔案: {filename}")
            file_content = self.extract_text_from_file(file_path)
            
            if not file_content or len(file_content.strip()) < 10:
                return self._create_error_result(filename, "檔案內容為空或過短，無法進行批改")
            
            # 2. 建立 prompt
            prompt = self.create_grading_prompt(file_content, custom_criteria)
            
            # 3. 呼叫 Vertex AI
            logger.info("正在呼叫 Vertex AI 進行批改...")
            ai_response = self._call_vertex_ai(prompt)
            
            # 4. 解析回應
            grading_result = self._parse_ai_response(ai_response)
            
            # 5. 補充元資訊
            processing_time = (datetime.now() - start_time).total_seconds()
            
            result = {
                **grading_result,
                "filename": filename,
                "graded_at": datetime.now().isoformat(),
                "ai_model": self.model_id,
                "processing_time": round(processing_time, 2),
                "word_count": len(file_content.split()),
                "char_count": len(file_content)
            }
            
            logger.info(f"✅ 批改完成 - 分數: {result.get('score', 'N/A')}, 處理時間: {processing_time:.2f}秒")
            return result
            
        except Exception as e:
            logger.error(f"❌ 批改過程發生錯誤: {str(e)}")
            return self._create_error_result(filename, str(e))
    
    def _call_vertex_ai(self, prompt: str) -> str:
        """呼叫 Vertex AI API"""
        try:
            from vertexai.generative_models import GenerativeModel
            
            # 載入模型
            model = GenerativeModel(self.model_id)
            
            # 設定生成參數
            generation_config = {
                "max_output_tokens": 1000,
                "temperature": 0.1,  # 較低的溫度確保回應一致性
                "top_p": 0.8,
                "top_k": 40
            }
            
            # 生成回應
            response = model.generate_content(
                prompt,
                generation_config=generation_config
            )
            
            return response.text
            
        except Exception as e:
            logger.error(f"Vertex AI API 呼叫失敗: {str(e)}")
            raise
    
    def _parse_ai_response(self, ai_response: str) -> Dict[str, Any]:
        """解析 AI 回應的 JSON"""
        try:
            # 清理回應文字，移除可能的 markdown 標記
            clean_response = ai_response.strip()
            if clean_response.startswith('```json'):
                clean_response = clean_response[7:]
            if clean_response.endswith('```'):
                clean_response = clean_response[:-3]
            clean_response = clean_response.strip()
            
            # 解析 JSON
            result = json.loads(clean_response)
            
            # 驗證必要欄位
            required_fields = ['score', 'comment', 'suggestion']
            for field in required_fields:
                if field not in result:
                    raise ValueError(f"AI 回應缺少必要欄位: {field}")
            
            # 驗證分數範圍
            score = float(result['score'])
            if not (1 <= score <= 10):
                raise ValueError(f"分數超出範圍 (1-10): {score}")
            
            return result
            
        except json.JSONDecodeError as e:
            logger.error(f"JSON 解析失敗: {str(e)}")
            logger.error(f"原始回應: {ai_response}")
            return self._create_fallback_result()
        except Exception as e:
            logger.error(f"回應處理失敗: {str(e)}")
            return self._create_fallback_result()
    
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
            "ai_model": self.model_id,
            "processing_time": 0,
            "error": True,
            "error_message": error_message
        }
    
    def _create_fallback_result(self) -> Dict[str, Any]:
        """建立備用結果（當 AI 回應解析失敗時）"""
        return {
            "score": 7,
            "comment": "AI 批改系統暫時無法提供詳細評語，但作業已收到。",
            "suggestion": "請確認作業內容完整，稍後可重新提交批改。",
            "strengths": "作業已成功上傳",
            "weaknesses": "系統回應解析異常",
            "fallback": True
        }

def create_grader_instance() -> VertexAIGrader:
    """建立 Vertex AI 批改器實例"""
    try:
        project_id = os.getenv('PROJECT_ID', 'homework-ai-grader')
        location = os.getenv('LOCATION', 'us-central1')
        model_id = os.getenv('MODEL_ID', 'gemini-1.5-pro')
        
        return VertexAIGrader(project_id, location, model_id)
    except Exception as e:
        logger.error(f"無法建立 Vertex AI 批改器: {str(e)}")
        raise
