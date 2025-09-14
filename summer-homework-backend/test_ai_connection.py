"""
測試 Vertex AI 連接的簡單腳本
"""
import os
from dotenv import load_dotenv

# 載入環境變數
load_dotenv()

def test_vertex_ai_connection():
    """測試 Vertex AI 連接"""
    try:
        print("🔍 檢查環境變數...")
        
        # 檢查必要的環境變數
        project_id = os.getenv('PROJECT_ID')
        location = os.getenv('LOCATION')
        credentials_path = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')
        
        print(f"PROJECT_ID: {project_id}")
        print(f"LOCATION: {location}")
        print(f"CREDENTIALS: {credentials_path}")
        
        if not all([project_id, location, credentials_path]):
            print("❌ 環境變數設定不完整")
            return False
        
        # 檢查認證檔案是否存在
        if not os.path.exists(credentials_path):
            print(f"❌ 認證檔案不存在: {credentials_path}")
            return False
        
        print("✅ 環境變數設定完整")
        
        # 測試 Vertex AI 連接
        print("🤖 測試 Vertex AI 連接...")
        from vertex_ai_integration import create_grader_instance
        
        grader = create_grader_instance()
        print("✅ Vertex AI 連接成功！")
        
        # 建立測試檔案
        test_content = "這是一篇測試作業，內容簡單但完整。"
        test_file = "test.txt"
        
        with open(test_file, 'w', encoding='utf-8') as f:
            f.write(test_content)
        
        print("📝 進行測試批改...")
        result = grader.grade_homework(test_file, "test.txt")
        
        print("🎉 測試批改結果:")
        print(f"分數: {result.get('score', 'N/A')}")
        print(f"評語: {result.get('comment', 'N/A')}")
        print(f"模型: {result.get('ai_model', 'N/A')}")
        
        # 清理測試檔案
        os.remove(test_file)
        
        return True
        
    except Exception as e:
        print(f"❌ 測試失敗: {str(e)}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("🧪 Vertex AI 連接測試")
    print("=" * 50)
    
    success = test_vertex_ai_connection()
    
    if success:
        print("\n🎉 所有測試通過！可以開始使用 AI 批改功能。")
    else:
        print("\n⚠️ 測試失敗，請檢查 GCP 設定。")
        print("\n📋 檢查清單:")
        print("1. 是否已啟用 Vertex AI API？")
        print("2. 服務帳戶是否有正確的權限？")
        print("3. service-account-key.json 檔案是否存在？")
        print("4. .env 檔案是否設定正確？")
