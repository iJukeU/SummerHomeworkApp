# GCP Vertex AI 權限問題排查和修正指南

## 問題描述
收到錯誤訊息：`403 Permission 'aiplatform.endpoints.predict' denied`

這表示你的服務帳戶缺少 Vertex AI 預測權限。

## 解決步驟

### 步驟 1：確認當前服務帳戶
1. 打開 [GCP Console](https://console.cloud.google.com/)
2. 選擇你的專案：`homework-ai-grader`
3. 前往 **IAM & Admin** > **Service Accounts**
4. 找到你正在使用的服務帳戶（應該與 `service-account-key.json` 檔案相對應）

### 步驟 2：檢查當前權限
1. 點選服務帳戶的電子郵件地址
2. 切換到 **PERMISSIONS** 標籤
3. 查看目前分配的角色列表

### 步驟 3：修正權限問題

#### 🚨 重要：Gemini 模型專用權限設定
如果你的錯誤訊息中包含 `gemini-1.0-pro` 或其他 Gemini 模型，需要額外設定：

**問題分析：**
- `Vertex AI User` 角色：包含一般 Vertex AI 權限，但**不包含 Publisher Models 權限**
- `AI Platform Developer` 角色：只包含舊版 AI Platform 權限（`ml.*`），**不包含新版 Vertex AI 權限**

**正確解決方案：**
1. 前往 **IAM & Admin** > **IAM**  
2. 找到你的服務帳戶
3. 點選編輯按鈕（鉛筆圖示）
4. 點選 **ADD ANOTHER ROLE**
5. **必須添加以下角色**：
   - `Vertex AI User` (`roles/aiplatform.user`) - 已有
   - **`Vertex AI Service Agent`** (`roles/aiplatform.serviceAgent`) - **新增這個！**

#### 方法 1：使用預設的 Vertex AI 角色（推薦）
1. 前往 **IAM & Admin** > **IAM**
2. 找到你的服務帳戶
3. 點選編輯按鈕（鉛筆圖示）
4. 點選 **ADD ANOTHER ROLE**
5. 添加以下角色之一：
   - `Vertex AI User` (`roles/aiplatform.user`)
   - `Vertex AI Admin` (`roles/aiplatform.admin`)（如果需要完整管理權限）
   - **`AI Platform Developer`** (`roles/ml.developer`) - **Gemini 模型必需**

#### 方法 2：創建自訂角色（進階用戶）
如果你需要更精細的權限控制：
1. 前往 **IAM & Admin** > **Roles**
2. 點選 **CREATE ROLE**
3. 添加以下權限：
   - `aiplatform.endpoints.predict`
   - `aiplatform.endpoints.list`
   - `aiplatform.models.get`
   - `aiplatform.models.list`
   - **`aiplatform.publishers.models.predict`** - **Gemini 模型必需**
   - **`ml.models.predict`** - **舊版 AI Platform 相容性**

### 步驟 4：啟用必要的 API
確認以下 API 已啟用：
1. 前往 **APIs & Services** > **Enabled APIs**
2. 搜尋並確認已啟用：
   - **Vertex AI API**
   - **Cloud AI Platform API**（舊版，可能仍需要）

如果未啟用，前往 **APIs & Services** > **Library** 搜尋並啟用它們。

### 步驟 5：驗證權限
完成權限設定後，權限可能需要幾分鐘才會生效。你可以：

1. 等待 5-10 分鐘
2. 重新啟動你的 Flask 應用程式：
   ```powershell
   cd C:\Users\EasonLo\SummerHomeworkApp\summer-homework-backend
   .\venv\Scripts\Activate.ps1
   python app.py
   ```
3. 測試文件上傳功能

### 常見問題排查

#### 問題：權限設定完成但仍然出現 403 錯誤
**解決方案：**
- 確認服務帳戶金鑰檔案是最新的
- 重新下載服務帳戶金鑰檔案（JSON 格式）
- 確認環境變數 `GOOGLE_APPLICATION_CREDENTIALS` 指向正確路徑

#### 問題：無法找到 Vertex AI 相關角色
**解決方案：**
- 確認你的 GCP 專案已啟用 Vertex AI API
- 檢查專案區域是否支援 Vertex AI（建議使用 `us-central1` 或 `asia-east1`）

#### 問題：服務帳戶沒有分配專案權限
**解決方案：**
1. 前往 **IAM & Admin** > **IAM**
2. 點選 **ADD** 添加新成員
3. 輸入服務帳戶電子郵件地址
4. 分配適當角色

### 推薦的最小權限集合
為了讓你的應用程式正常運作，建議為服務帳戶分配：

1. **基本角色：**
   - `Vertex AI User` (`roles/aiplatform.user`) - 已有
   - **`Vertex AI Admin`** (`roles/aiplatform.admin`) - **建議新增，包含完整 Vertex AI 權限**

2. **額外權限（如果需要）：**
   - `Storage Object Viewer`（如果需要讀取 Cloud Storage 中的模型）
   - `Logging Writer`（用於寫入日誌）

### 🎯 立即解決方案
根據你的錯誤訊息，請立即執行以下步驟：

**原因分析：**
你的服務帳戶缺少 `aiplatform.publishers.models.predict` 權限。現有的角色不足：
- ✅ `Vertex AI User` - 有一般 Vertex AI 權限
- ✅ `AI Platform Developer` - 只有舊版 AI Platform 權限（`ml.*`）
- ❌ **缺少 Publisher Models 權限**

**解決步驟：**
1. **打開 GCP Console**
2. **前往 IAM & Admin > IAM**  
3. **找到你的服務帳戶並編輯**
4. **添加角色：`Vertex AI Service Agent` 或 `Vertex AI Admin`**
   - 選擇 `Vertex AI Admin` (`roles/aiplatform.admin`) **最簡單**
   - 或 `Vertex AI Service Agent` (`roles/aiplatform.serviceAgent`)
5. **儲存變更**
6. **等待 2-3 分鐘讓權限生效**  
7. **重新測試上傳功能**

### 測試命令
完成設定後，可以執行測試：

```powershell
cd C:\Users\EasonLo\SummerHomeworkApp\summer-homework-backend
.\venv\Scripts\Activate.ps1
python test_ai_connection.py
```

### 驗證清單
- [ ] 服務帳戶已分配 `Vertex AI User` 角色
- [ ] Vertex AI API 已啟用
- [ ] 服務帳戶金鑰檔案路徑正確
- [ ] 等待權限生效（5-10 分鐘）
- [ ] 重新啟動應用程式
- [ ] 測試文件上傳功能

如果按照這些步驟操作後仍有問題，請提供詳細的錯誤訊息以便進一步排查。
