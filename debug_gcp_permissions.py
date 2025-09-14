#!/usr/bin/env python3
"""
GCP 權限調試腳本
檢查當前服務帳戶的實際權限和配置
"""

import os
import json
from google.cloud import aiplatform
from google.auth import default
from google.auth.transport.requests import Request

def check_service_account_info():
    """檢查當前服務帳戶資訊"""
    print("🔍 檢查服務帳戶配置...")
    
    # 檢查環境變數
    cred_path = os.environ.get('GOOGLE_APPLICATION_CREDENTIALS')
    print(f"📁 服務帳戶金鑰路徑: {cred_path}")
    
    if cred_path and os.path.exists(cred_path):
        try:
            with open(cred_path, 'r', encoding='utf-8') as f:
                creds = json.load(f)
                print(f"📧 服務帳戶郵件: {creds.get('client_email', 'N/A')}")
                print(f"🏠 專案 ID: {creds.get('project_id', 'N/A')}")
        except Exception as e:
            print(f"❌ 無法讀取服務帳戶檔案: {e}")
    else:
        print("❌ 服務帳戶金鑰檔案不存在或未設定")
    
    # 檢查預設認證
    try:
        credentials, project = default()
        print(f"🔐 預設認證專案: {project}")
        
        # 嘗試刷新 token
        if hasattr(credentials, 'refresh'):
            request = Request()
            credentials.refresh(request)
            print("✅ 認證 token 已刷新")
        
    except Exception as e:
        print(f"❌ 認證失敗: {e}")

def check_vertex_ai_access():
    """檢查 Vertex AI 存取權限"""
    print("\n🤖 檢查 Vertex AI 存取...")
    
    try:
        # 初始化 Vertex AI
        aiplatform.init(project="homework-ai-grader", location="us-central1")
        print("✅ Vertex AI 初始化成功")
        
        # 嘗試列出模型 (較輕量的測試)
        try:
            from google.cloud.aiplatform_v1 import ModelServiceClient
            client = ModelServiceClient()
            parent = "projects/homework-ai-grader/locations/us-central1"
            
            # 這個請求需要較少的權限
            print(f"🔍 嘗試列出模型 (parent: {parent})...")
            response = client.list_models(parent=parent, page_size=1)
            print("✅ 成功存取 Vertex AI 模型服務")
            
        except Exception as model_error:
            print(f"❌ 模型服務存取失敗: {model_error}")
            
    except Exception as e:
        print(f"❌ Vertex AI 初始化失敗: {e}")

def test_specific_permission():
    """測試特定的 Gemini 模型權限"""
    print("\n🎯 測試 Gemini 模型權限...")
    
    try:
        from vertexai.generative_models import GenerativeModel
        import vertexai
        
        # 初始化
        vertexai.init(project="homework-ai-grader", location="us-central1")
        
        # 嘗試初始化 Gemini 模型
        model = GenerativeModel("gemini-1.0-pro")
        print("✅ Gemini 模型初始化成功")
        
        # 嘗試簡單的生成請求
        try:
            response = model.generate_content("Hello, this is a test.")
            print("✅ 成功呼叫 Gemini API")
            print(f"📝 回應: {response.text[:100]}...")
        except Exception as gen_error:
            print(f"❌ Gemini API 呼叫失敗: {gen_error}")
            
    except Exception as e:
        print(f"❌ Gemini 測試失敗: {e}")

def main():
    print("🛠️  GCP 權限調試工具")
    print("=" * 50)
    
    check_service_account_info()
    check_vertex_ai_access()
    test_specific_permission()
    
    print("\n" + "=" * 50)
    print("🔧 建議的後續步驟:")
    print("1. 確認 Vertex AI Admin 角色已正確分配")
    print("2. 等待權限生效 (5-10 分鐘)")
    print("3. 如果仍有問題，嘗試重新下載服務帳戶金鑰")

if __name__ == "__main__":
    main()
