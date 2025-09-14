"""
簡單的後端連接測試腳本
"""
import requests
import json

def test_backend_connection():
    """測試後端各個端點"""
    base_url = "http://localhost:5001"
    
    print("🔍 測試後端連接...")
    print("=" * 50)
    
    # 測試健康檢查
    try:
        print("📡 測試健康檢查端點...")
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            data = response.json()
            print("✅ 健康檢查成功！")
            print(f"   狀態: {data.get('status')}")
            print(f"   版本: {data.get('version')}")
            if 'ai_status' in data:
                ai_status = data['ai_status']
                print(f"   AI 模式: {ai_status.get('mode')}")
                print(f"   AI 狀態: {'啟用' if ai_status.get('enabled') else '停用'}")
            print()
        else:
            print(f"❌ 健康檢查失敗，狀態碼: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ 連接失敗: {str(e)}")
        return False
    
    # 測試所有結果端點
    try:
        print("📊 測試結果查詢端點...")
        response = requests.get(f"{base_url}/results")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ 結果查詢成功！找到 {data.get('count', 0)} 筆記錄")
        else:
            print(f"⚠️ 結果查詢失敗，狀態碼: {response.status_code}")
    except Exception as e:
        print(f"❌ 結果查詢錯誤: {str(e)}")
    
    print()
    print("🎉 後端連接測試完成！")
    return True

if __name__ == "__main__":
    success = test_backend_connection()
    if success:
        print("\n✅ 後端運行正常，可以進行前端測試。")
    else:
        print("\n❌ 後端連接有問題，請檢查伺服器。")
