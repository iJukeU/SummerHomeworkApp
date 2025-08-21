"""
Vertex AI 整合模組
當助教提供 LLM 串接範例後，這裡將替換模擬批改功能
"""

import os
from typing import Dict, Any
# from google.cloud import aiplatform  # 未來會使用

class VertexAIGrader:
    def __init__(self):
        """初始化 Vertex AI 連接"""
        # 未來會在這裡設定 GCP 認證和專案資訊
        pass
    
    def grade_homework(self, file_path: str, filename: str) -> Dict[str, Any]:
        """
        使用 Vertex AI 批改作業
        目前返回模擬資料，未來會呼叫真實的 LLM API
        """
        # 未來的實作會像這樣：
        # 1. 讀取檔案內容
        # 2. 準備 prompt
        # 3. 呼叫 Vertex AI API
        # 4. 解析回應並格式化結果
        
        # 目前先返回模擬資料
        import random
        from datetime import datetime
        
        scores = [7, 8, 9, 6, 8.5, 7.5, 9.5]
        comments = [
            "作業內容清晰，但可增加更多細節。",
            "論點明確，結構完整，表現優秀。",
            "內容豐富，但部分段落需要更好的邏輯連接。",
            "基本要求已達成，建議加強分析深度。",
            "創意十足，但需要更多學術支持。"
        ]
        suggestions = [
            "試著提供更多例證支持論點。",
            "可以加入圖表或數據來強化說服力。",
            "建議參考更多權威資料來源。",
            "段落之間的轉換可以更加順暢。",
            "結論部分可以更加深入和具體。"
        ]
        
        return {
            "score": random.choice(scores),
            "comment": random.choice(comments),
            "suggestion": random.choice(suggestions),
            "filename": filename,
            "graded_at": datetime.now().isoformat(),
            "ai_model": "vertex-ai-gemini-pro",  # 未來會是真實的模型名稱
            "processing_time": round(random.uniform(2.5, 5.2), 2)  # 模擬處理時間
        }

def create_grading_prompt(file_content: str) -> str:
    """
    建立批改作業的 prompt
    未來會根據作業類型和要求調整
    """
    prompt = f"""
    請以專業教師的角度批改以下學生作業。

    作業內容：
    {file_content}

    請從以下面向評分並給出建議：
    1. 內容完整性和正確性
    2. 邏輯結構和組織
    3. 語言表達和文字品質
    4. 創新性和深度思考

    請以JSON格式回應，包含：
    - score: 數字分數（1-10）
    - comment: 具體評語（50-100字）
    - suggestion: 改進建議（50-100字）
    """
    return prompt
