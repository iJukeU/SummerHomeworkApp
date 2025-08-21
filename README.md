# 作業上傳與批改系統

一個基於 React + Flask 的作業自動批改系統，使用 AI 技術協助教師批改學生作業。

## 📋 專案概述

### 功能特色
- 🔄 **前後端分離**：React 前端 + Flask 後端
- 📁 **檔案上傳**：支援 TXT、PDF、DOC、DOCX 格式
- 🤖 **AI 批改**：整合 Google Cloud Vertex AI（準備中）
- 📊 **後台管理**：批改統計、設定管理
- 🎨 **響應式設計**：美觀的使用者介面

### 技術架構
```
前端 (React)                 後端 (Flask)                AI 服務
┌─────────────────┐         ┌─────────────────┐         ┌─────────────────┐
│ • 檔案上傳介面    │  HTTP   │ • 檔案處理       │  API   │ • Vertex AI     │
│ • 結果顯示       │ <────> │ • AI 批改整合     │ <────> │ • Gemini Pro    │
│ • 載入動畫       │         │ • 結果儲存       │         │ • 文字分析       │
│ • 錯誤處理       │         │ • 後台管理       │         │                │
└─────────────────┘         └─────────────────┘         └─────────────────┘
   localhost:3001              localhost:5000              Google Cloud
```

## 🚀 快速開始

### 環境需求
- Node.js v20.x
- Python 3.11+
- Chrome 瀏覽器

### 安裝步驟

1. **啟動後端**：
   ```powershell
   cd summer-homework-backend
   .\venv\Scripts\Activate.ps1
   python app.py
   ```

2. **啟動前端**：
   ```powershell
   cd summer-homework-frontend
   npm start
   ```

3. **訪問應用**：
   - 前端：http://localhost:3001
   - 後端 API：http://localhost:5000

## 📁 專案結構

```
SummerHomeworkApp/
├── summer-homework-frontend/          # React 前端
│   ├── public/
│   ├── src/
│   │   ├── App.js                    # 主要元件
│   │   ├── App.css                   # 樣式檔案
│   │   └── index.js                  # 入口點
│   └── package.json                  # 依賴管理
│
├── summer-homework-backend/           # Flask 後端
│   ├── app.py                        # 主要應用
│   ├── vertex_ai_integration.py      # AI 整合（準備中）
│   ├── requirements.txt              # Python 依賴
│   ├── .env                         # 環境變數
│   ├── uploads/                     # 上傳檔案存放
│   ├── results/                     # 批改結果存放
│   └── venv/                        # Python 虛擬環境
│
└── README.md                         # 專案說明
```

## 🔧 API 端點

### 公開 API
- `GET /` - 健康檢查
- `POST /upload` - 上傳檔案並批改
- `GET /result/<id>` - 獲取批改結果

### 後台 API
- `GET /results` - 獲取所有批改記錄
- `GET /admin/statistics` - 獲取統計資料
- `GET/POST /admin/settings` - 管理系統設定

## 🔄 開發進度

### ✅ 已完成
- [x] React 前端基礎架構
- [x] Flask 後端 API
- [x] 檔案上傳功能
- [x] 模擬 AI 批改
- [x] 前後端連接
- [x] 錯誤處理和載入狀態
- [x] 後台管理 API
- [x] 跨域請求設定

### 🔄 進行中
- [ ] Vertex AI 整合（等待助教範例）
- [ ] 後台管理介面
- [ ] 檔案內容解析

### 📋 待完成
- [ ] 使用者認證系統
- [ ] 資料庫整合
- [ ] 自定義批改標準
- [ ] 批改歷史記錄
- [ ] 檔案預覽功能

## 🤝 團隊協作

### Git 工作流程
1. 每次開發前：`git pull origin main`
2. 完成功能後：`git add . && git commit -m "描述"`
3. 推送到遠端：`git push origin main`

### 分工建議
- **前端負責**：UI/UX 設計、使用者體驗
- **後端負責**：API 開發、資料處理
- **AI 整合負責**：Vertex AI 串接、模型調優

## 📞 聯絡資訊

- **助教 Benson**：將提供 Vertex AI 整合範例
- **專案倉庫**：（待建立 GitHub 連結）

---

**最後更新**：2025年8月21日
**版本**：v1.0.0 - 基礎功能完成
