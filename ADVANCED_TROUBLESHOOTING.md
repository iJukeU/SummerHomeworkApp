# GCP API 和權限驗證指令

## 檢查必要的 API 是否啟用

請在 GCP Console 中執行以下檢查：

### 步驟 1：檢查 API 啟用狀態
1. 前往 [GCP Console API Library](https://console.cloud.google.com/apis/library)
2. 確保你選擇了正確的專案：`homework-ai-grader`
3. 搜尋並確認以下 API **必須全部啟用**：
   
   ✅ **Vertex AI API** 
   - 完整名稱：`Vertex AI API`
   - API 名稱：`aiplatform.googleapis.com`
   
   ✅ **AI Platform Training & Prediction API**
   - 完整名稱：`AI Platform Training & Prediction API` 
   - API 名稱：`ml.googleapis.com`
   
   ✅ **Cloud Resource Manager API**
   - 完整名稱：`Cloud Resource Manager API`
   - API 名稱：`cloudresourcemanager.googleapis.com`

### 步驟 2：驗證服務帳戶權限
在 **IAM & Admin > IAM** 中找到服務帳戶：
`homework-ai-grader@homework-ai-grader.iam.gserviceaccount.com`

**必須確保有以下角色**：
1. ✅ **Vertex AI User** (`roles/aiplatform.user`)
2. ✅ **Vertex AI Admin** (`roles/aiplatform.admin`) ← **最重要**
3. ✅ **AI Platform Developer** (`roles/ml.developer`)

### 步驟 3：如果上述都正確，嘗試以下解決方案

#### 方案 A：等待更長時間
GCP 權限在某些情況下可能需要 **30-60 分鐘** 才能完全生效，特別是新建立的服務帳戶或新添加的角色。

#### 方案 B：使用不同的 Gemini 模型
可能 `gemini-1.0-pro` 在某些區域有特殊限制，可以嘗試其他模型。

#### 方案 C：檢查專案配額
前往 **IAM & Admin > Quotas** 確認 Vertex AI 相關配額沒有達到上限。

### 步驟 4：終極解決方案 - 重新創建服務帳戶
如果以上都無效，可能需要：
1. 刪除現有服務帳戶
2. 重新創建服務帳戶
3. 重新分配所有權限
4. 重新下載金鑰

## 立即檢查清單
- [ ] Vertex AI API 已啟用
- [ ] AI Platform Training & Prediction API 已啟用  
- [ ] Cloud Resource Manager API 已啟用
- [ ] 服務帳戶有 Vertex AI Admin 角色
- [ ] 等待了 30 分鐘以上讓權限生效
- [ ] 專案配額沒有達到上限
