# 📋 專案備份與重要檔案清單

## 🔥 關鍵檔案（絕對不能遺失）

### 後端核心檔案
- [ ] `summer-homework-backend/app.py` - 主要 Flask 應用
- [ ] `summer-homework-backend/requirements.txt` - Python 依賴清單
- [ ] `summer-homework-backend/vertex_ai_integration.py` - AI 整合準備

### 前端核心檔案
- [ ] `summer-homework-frontend/src/App.js` - React 主元件
- [ ] `summer-homework-frontend/src/App.css` - 主要樣式
- [ ] `summer-homework-frontend/package.json` - Node.js 依賴

### 配置檔案
- [ ] `.gitignore` - Git 忽略規則
- [ ] `README.md` - 專案說明
- [ ] `GITHUB_SETUP.md` - GitHub 設定指南

## 🚨 敏感檔案（不要提交到 Git）

### 環境變數檔案
- `summer-homework-backend/.env` - 包含 API 金鑰
- `summer-homework-backend/.env.local` - 本地環境變數

### 使用者資料
- `summer-homework-backend/uploads/` - 上傳的檔案
- `summer-homework-backend/results/` - 批改結果

### 系統檔案
- `summer-homework-backend/venv/` - Python 虛擬環境
- `summer-homework-frontend/node_modules/` - Node.js 依賴

## 💾 備份策略建議

### 1. Git 版本控制（主要）
- ✅ 程式碼檔案
- ✅ 配置檔案
- ✅ 文檔檔案
- ❌ 依賴套件
- ❌ 使用者資料

### 2. 雲端儲存備份（次要）
推薦使用 Google Drive 或 OneDrive 備份：
- 整個專案資料夾壓縮檔
- .env 檔案（單獨加密保存）
- 重要的測試檔案

### 3. 本地備份（緊急）
定期建立專案快照：
```powershell
# 建立備份
$date = Get-Date -Format "yyyyMMdd_HHmm"
Compress-Archive -Path "C:\Users\EasonLo\SummerHomeworkApp" -DestinationPath "C:\Backup\SummerHomeworkApp_$date.zip"
```

## 🔄 恢復環境指南

如果需要在新電腦上恢復專案：

### 1. 克隆專案
```powershell
git clone https://github.com/你的用戶名/summer-homework-app.git
cd summer-homework-app
```

### 2. 後端環境重建
```powershell
cd summer-homework-backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
# 建立 .env 檔案並填入必要的環境變數
copy .env.example .env
```

### 3. 前端環境重建
```powershell
cd summer-homework-frontend
npm install
npm start
```

### 4. 測試系統
- 啟動後端：`python app.py`
- 啟動前端：`npm start`
- 測試上傳功能

## 📞 緊急聯絡清單

- **主要開發者**：你的姓名和聯絡方式
- **助教 Benson**：提供 AI 整合支援
- **組員**：協作夥伴聯絡方式
- **GitHub 倉庫**：https://github.com/你的用戶名/summer-homework-app

---

**備份檢查日期**：每週檢查一次
**下次備份時間**：____年____月____日
