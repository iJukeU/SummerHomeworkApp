# 🚀 GitHub 遠端倉庫設定指南

## 步驟一：建立 GitHub 倉庫

1. **登入 GitHub**：https://github.com
2. **建立新倉庫**：
   - 點擊右上角 "+" → "New repository"
   - Repository name: `summer-homework-app`
   - Description: `作業上傳與 AI 批改系統`
   - 選擇 Public 或 Private
   - **不要**勾選 "Initialize with README"（因為我們已經有了）
   - 點擊 "Create repository"

## 步驟二：連接本地與遠端倉庫

複製以下命令到終端執行：

```powershell
# 添加遠端倉庫（替換成你的 GitHub 用戶名）
git remote add origin https://github.com/你的用戶名/summer-homework-app.git

# 推送到 GitHub
git branch -M main
git push -u origin main
```

## 步驟三：團隊協作設定

1. **邀請組員**：
   - 進入 GitHub 倉庫頁面
   - Settings → Manage access → Invite a collaborator
   - 輸入組員的 GitHub 用戶名或 email

2. **組員克隆專案**：
   ```powershell
   git clone https://github.com/你的用戶名/summer-homework-app.git
   cd summer-homework-app
   ```

3. **組員環境設定**：
   ```powershell
   # 後端設定
   cd summer-homework-backend
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt

   # 前端設定
   cd ..\summer-homework-frontend
   npm install
   ```

## 步驟四：日常工作流程

### 開始工作前
```powershell
git pull origin main  # 獲取最新程式碼
```

### 完成功能後
```powershell
git add .
git commit -m "功能描述"
git push origin main
```

### 衝突處理
如果出現衝突：
```powershell
git pull origin main  # 先拉取最新程式碼
# 手動解決衝突
git add .
git commit -m "解決合併衝突"
git push origin main
```

## 📋 提交訊息規範

使用以下格式編寫提交訊息：

- `✨ feat: 新增功能描述`
- `🐛 fix: 修復錯誤描述` 
- `📚 docs: 更新文檔`
- `🎨 style: 樣式調整`
- `♻️ refactor: 程式碼重構`
- `🧪 test: 測試相關`

範例：
```
✨ feat: 新增檔案預覽功能
🐛 fix: 修復檔案上傳失敗問題
📚 docs: 更新 API 文檔
```
