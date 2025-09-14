# Gemini Publisher Models 權限終極解決指南

## 問題分析
錯誤訊息：`403 Permission 'aiplatform.endpoints.predict' denied on resource '//aiplatform.googleapis.com/projects/homework-ai-grader/locations/us-central1/publishers/google/models/gemini-1.5-flash-001'`

這個錯誤表示問題在於 **Publisher Models** 的特殊權限需求。

## 🎯 立即解決方案

### 步驟 1：添加 Generative AI Administrator 角色
這是 Gemini 模型的專用管理員角色：

1. 前往 **GCP Console > IAM & Admin > IAM**
2. 找到服務帳戶：`homework-ai-grader@homework-ai-grader.iam.gserviceaccount.com`
3. 點選編輯（鉛筆圖示）
4. 點選 **ADD ANOTHER ROLE**
5. 搜尋並添加：**`Generative AI Administrator`** (`roles/aiplatform.admin`)

### 步驟 2：如果找不到上述角色，嘗試以下組合
添加這些角色的組合：

1. **`Vertex AI Administrator`** (`roles/aiplatform.admin`)
2. **`Service Usage Consumer`** (`roles/serviceusage.serviceUsageConsumer`)
3. **`Project IAM Admin`** (`roles/resourcemanager.projectIamAdmin`) - **僅在測試期間**

### 步驟 3：啟用 Generative AI API
1. 前往 **APIs & Services > Library**
2. 搜尋 **"Generative Language API"** 或 **"Generative AI API"**
3. 確保啟用

### 步驟 4：檢查專案設定
確認專案設定：
1. 前往 **IAM & Admin > Settings**
2. 檢查 **Organization Policy** 是否有限制
3. 確認專案沒有被組織政策阻擋

## 🔧 替代解決方案

### 方案 A：使用 Vertex AI Endpoints（推薦）
修改代碼使用 Vertex AI Endpoints 而不是 Publisher Models：

```python
# 在 vertex_ai_integration.py 中
# 改為使用 Vertex AI 的標準端點而不是 Publisher Models
```

### 方案 B：變更專案區域
有時某些區域對 Publisher Models 有限制：
1. 嘗試將 LOCATION 改為 `us-central1` -> `us-east1`
2. 或嘗試 `europe-west1`

### 方案 C：使用服務帳戶模擬
如果組織政策限制嚴格：
1. 創建一個具有更高權限的服務帳戶
2. 使用服務帳戶模擬功能

## 🚨 終極解決方案：角色組合

請嘗試為服務帳戶添加以下**完整**角色組合：

1. ✅ **`Vertex AI User`** (`roles/aiplatform.user`)
2. ✅ **`Vertex AI Administrator`** (`roles/aiplatform.admin`) 
3. ✅ **`AI Platform Developer`** (`roles/ml.developer`)
4. 🆕 **`Service Usage Consumer`** (`roles/serviceusage.serviceUsageConsumer`)
5. 🆕 **`Project Editor`** (`roles/editor`) - **暫時測試用**

⚠️ **注意：** `Project Editor` 是高權限角色，僅用於測試。如果有效，後續可以縮小權限範圍。

## 🔍 驗證步驟

添加角色後：
1. 等待 **10-15 分鐘** 讓權限完全生效
2. 重新下載服務帳戶金鑰（可選）
3. 重新啟動後端應用程式
4. 測試檔案上傳

## 📞 如果仍然失敗

這可能表示：
1. 組織層級的政策限制
2. GCP 專案的特殊限制
3. 需要聯繫 Google Cloud 支援

讓我們先嘗試添加 `Project Editor` 角色進行測試！
