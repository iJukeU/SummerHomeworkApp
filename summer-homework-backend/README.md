# Summer Homework Backend

這是一個使用 Flask 建立的作業批改系統後端，支援檔案上傳和 AI 批改功能。

## 功能特色

- 📁 **檔案上傳**: 支援 TXT, PDF, DOC, DOCX 格式
- 🤖 **AI 批改**: 整合 Google Cloud Vertex AI（開發中）
- 🔒 **安全性**: 檔案類型檢查、檔案大小限制
- 🌐 **CORS 支援**: 與前端 React 應用完美整合
- 📊 **結果管理**: 批改結果持久化儲存

## 快速開始

### 1. 環境設定

```bash
# 切換到後端目錄
cd summer-homework-backend

# 建立虛擬環境（推薦）
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# 安裝相依套件
pip install -r requirements.txt
```

### 2. 啟動伺服器

```bash
python app.py
```

伺服器將在 `http://127.0.0.1:5000` 啟動

### 3. API 測試

```bash
# 健康檢查
curl http://127.0.0.1:5000/

# 檔案上傳測試（使用 Postman 或類似工具）
POST http://127.0.0.1:5000/upload
Content-Type: multipart/form-data
Body: file=@your-homework.txt
```

## API 端點

### GET /
- **用途**: 健康檢查
- **回應**: 伺服器狀態資訊

### POST /upload
- **用途**: 上傳檔案並進行 AI 批改
- **參數**: `file` (multipart/form-data)
- **支援格式**: `.txt`, `.pdf`, `.doc`, `.docx`
- **檔案大小限制**: 16MB
- **回應**: 
  ```json
  {
    "success": true,
    "message": "檔案上傳並批改完成",
    "result": {
      "score": 8.5,
      "comment": "作業內容清晰，但可增加更多細節。",
      "suggestion": "試著提供更多例證支持論點。",
      "filename": "homework.txt",
      "file_id": "uuid-string",
      "graded_at": "2025-08-21T10:30:00"
    }
  }
  ```

### GET /result/<file_id>
- **用途**: 獲取特定檔案的批改結果
- **參數**: `file_id` (URL 路徑參數)
- **回應**: 批改結果詳情

### GET /results
- **用途**: 獲取所有批改結果（管理後台用）
- **回應**: 所有批改結果列表

## 資料夾結構

```
summer-homework-backend/
├── app.py              # 主要 Flask 應用
├── requirements.txt    # Python 相依套件
├── README.md          # 說明文件
├── .gitignore         # Git 忽略檔案
├── uploads/           # 上傳檔案儲存（自動建立）
└── results/           # 批改結果儲存（自動建立）
```

## 開發階段

### 目前狀態
- ✅ 基本 Flask 伺服器
- ✅ 檔案上傳功能
- ✅ 模擬 AI 批改
- ✅ CORS 支援
- ✅ 錯誤處理

### 未來規劃
- 🔄 整合 Google Cloud Vertex AI
- 🔄 新增使用者驗證
- 🔄 批改設定管理
- 🔄 資料庫整合
- 🔄 檔案內容解析（PDF、DOC）

## 環境變數

建立 `.env` 檔案來設定環境變數：

```env
FLASK_ENV=development
FLASK_DEBUG=True
UPLOAD_FOLDER=uploads
RESULTS_FOLDER=results
MAX_FILE_SIZE=16777216
GOOGLE_CLOUD_PROJECT=your-project-id
```

## Vertex AI 整合（開發中）

未來將整合 Google Cloud Vertex AI：

1. **設定 GCP 專案**
2. **啟用 Vertex AI API**
3. **服務帳戶金鑰設定**
4. **修改 `simulate_ai_grading` 函數**

```python
# 未來的 Vertex AI 整合範例
from google.cloud import aiplatform

def vertex_ai_grading(file_content, prompt):
    # Vertex AI 呼叫邏輯
    pass
```

## 疑難排解

### 常見問題

1. **模組匯入錯誤**
   ```bash
   pip install -r requirements.txt
   ```

2. **CORS 錯誤**
   - 確認已安裝 `flask-cors`
   - 檢查前端請求 URL

3. **檔案上傳失敗**
   - 檢查檔案大小（< 16MB）
   - 確認檔案格式支援

## 聯絡資訊

如有問題請聯繫開發團隊或參考 [Flask 官方文件](https://flask.palletsprojects.com/)
