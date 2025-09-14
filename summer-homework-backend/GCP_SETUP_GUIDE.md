# 🔑 Google Cloud Platform 認證設定指南

## 步驟 1：啟用必要的 API

1. **前往 GCP 主控台**：https://console.cloud.google.com
2. **選擇你的專案**：`homework-ai-grader`
3. **前往 API 與服務 > 資料庫**：https://console.cloud.google.com/apis/library
4. **啟用以下 API**：
   - ✅ Vertex AI API
   - ✅ Cloud AI Platform API
   - ✅ Cloud Storage API
   - ✅ Cloud Resource Manager API

## 步驟 2：建立服務帳戶

1. **前往 IAM 與管理 > 服務帳戶**：https://console.cloud.google.com/iam-admin/serviceaccounts
2. **點擊「建立服務帳戶」**
3. **填入資訊**：
   - 服務帳戶名稱：`homework-ai-grader-service`
   - 服務帳戶 ID：`homework-ai-grader-service`
   - 說明：`AI homework grading service account`
4. **點擊「建立並繼續」**

## 步驟 3：分配權限

為服務帳戶分配以下角色：
- ✅ **Vertex AI User** - 使用 Vertex AI 服務
- ✅ **AI Platform Developer** - 存取 AI Platform 資源
- ✅ **Storage Object Viewer** - 讀取 Cloud Storage（如果需要）

1. **在「將此服務帳戶的存取權授予專案」區段**
2. **點擊「選取角色」下拉選單**
3. **依序加入上述角色**
4. **點擊「繼續」**

## 步驟 4：建立並下載金鑰

1. **點擊「完成」建立服務帳戶**
2. **在服務帳戶清單中，找到剛建立的帳戶**
3. **點擊帳戶名稱進入詳細頁面**
4. **切換到「金鑰」分頁**
5. **點擊「新增金鑰」> 「建立新金鑰」**
6. **選擇「JSON」格式**
7. **點擊「建立」**

## 步驟 5：儲存金鑰檔案

1. **下載的 JSON 檔案會類似這樣**：
   ```
   homework-ai-grader-1a2b3c4d5e6f.json
   ```

2. **重新命名檔案為**：
   ```
   service-account-key.json
   ```

3. **將檔案移動到後端專案目錄**：
   ```
   C:\Users\EasonLo\SummerHomeworkApp\summer-homework-backend\service-account-key.json
   ```

## 步驟 6：驗證設定

執行以下命令測試認證：

```powershell
# 在後端目錄中
cd summer-homework-backend
.\venv\Scripts\Activate.ps1

# 測試認證
python -c "
import os
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'service-account-key.json'
from google.cloud import aiplatform
aiplatform.init(project='homework-ai-grader', location='us-central1')
print('✅ Google Cloud 認證成功！')
"
```

## ⚠️ 重要安全提醒

1. **絕對不要**將 `service-account-key.json` 提交到 Git
2. **確保** `.gitignore` 包含這個檔案
3. **備份**金鑰檔案到安全的地方
4. **定期輪換**服務帳戶金鑰（建議每 90 天）

## 🔧 環境變數檢查

確認你的 `.env` 檔案包含：
```
GOOGLE_APPLICATION_CREDENTIALS=service-account-key.json
PROJECT_ID=homework-ai-grader
LOCATION=us-central1
MODEL_ID=gemini-1.5-flash-001
```

---

**完成這些步驟後，請回到 VS Code 告訴我已經完成，我將繼續下一步的 AI 整合程式碼撰寫。**
