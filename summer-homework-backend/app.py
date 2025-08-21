from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
import uuid
import json
from datetime import datetime

# 初始化 Flask 應用
app = Flask(__name__)
CORS(app)  # 允許前端跨域請求

# 設定檔案上傳參數
UPLOAD_FOLDER = 'uploads'
RESULTS_FOLDER = 'results'
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'doc', 'docx'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['RESULTS_FOLDER'] = RESULTS_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# 確保必要的資料夾存在
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULTS_FOLDER, exist_ok=True)

def allowed_file(filename):
    """檢查檔案類型是否被允許"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def simulate_ai_grading(filename, file_path):
    """模擬 AI 批改 - 未來會替換為 Vertex AI"""
    # 這裡暫時使用模擬資料，未來會整合 Vertex AI
    import random
    
    scores = [7, 8, 9, 6, 8.5, 7.5, 9.5]
    comments = [
        "作業內容清晰，但可增加更多細節。",
        "論點明確，結構完整，表現優秀。",
        "內容豐富，但部分段落需要更好的邏輯連接。",
        "基本要求已達成，建議加強分析深度。",
        "創意十足，但需要更多學術支持。"
    ]
    suggestions = [
        "試著提供更多例證支持論點。",
        "可以加入圖表或數據來強化說服力。",
        "建議參考更多權威資料來源。",
        "段落之間的轉換可以更加順暢。",
        "結論部分可以更加深入和具體。"
    ]
    
    return {
        "score": random.choice(scores),
        "comment": random.choice(comments),
        "suggestion": random.choice(suggestions),
        "filename": filename,
        "graded_at": datetime.now().isoformat()
    }

@app.route('/', methods=['GET'])
def health_check():
    """健康檢查端點"""
    return jsonify({
        "status": "healthy",
        "message": "Summer Homework Backend API is running",
        "version": "1.0.0"
    })

@app.route('/upload', methods=['POST'])
def upload_file():
    """處理檔案上傳和批改"""
    try:
        # 檢查是否有檔案被上傳
        if 'file' not in request.files:
            return jsonify({"error": "沒有找到檔案"}), 400
        
        file = request.files['file']
        
        # 檢查檔案名是否為空
        if file.filename == '':
            return jsonify({"error": "沒有選擇檔案"}), 400
        
        # 檢查檔案類型
        if not allowed_file(file.filename):
            return jsonify({"error": "不支援的檔案格式"}), 400
        
        if file:
            # 生成安全的檔案名
            original_filename = secure_filename(file.filename)
            file_id = str(uuid.uuid4())
            filename = f"{file_id}_{original_filename}"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            # 儲存檔案
            file.save(file_path)
            
            # 模擬 AI 批改
            result = simulate_ai_grading(original_filename, file_path)
            result['file_id'] = file_id
            
            # 儲存批改結果
            result_file_path = os.path.join(app.config['RESULTS_FOLDER'], f"{file_id}.json")
            with open(result_file_path, 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
            
            return jsonify({
                "success": True,
                "message": "檔案上傳並批改完成",
                "result": result
            })
    
    except Exception as e:
        return jsonify({"error": f"處理檔案時發生錯誤: {str(e)}"}), 500

@app.route('/result/<file_id>', methods=['GET'])
def get_result(file_id):
    """根據檔案ID獲取批改結果"""
    try:
        result_file_path = os.path.join(app.config['RESULTS_FOLDER'], f"{file_id}.json")
        
        if not os.path.exists(result_file_path):
            return jsonify({"error": "找不到批改結果"}), 404
        
        with open(result_file_path, 'r', encoding='utf-8') as f:
            result = json.load(f)
        
        return jsonify({
            "success": True,
            "result": result
        })
    
    except Exception as e:
        return jsonify({"error": f"獲取結果時發生錯誤: {str(e)}"}), 500

@app.route('/results', methods=['GET'])
def get_all_results():
    """獲取所有批改結果（用於後台管理）"""
    try:
        results = []
        results_dir = app.config['RESULTS_FOLDER']
        
        for filename in os.listdir(results_dir):
            if filename.endswith('.json'):
                with open(os.path.join(results_dir, filename), 'r', encoding='utf-8') as f:
                    result = json.load(f)
                    results.append(result)
        
        # 按時間排序（最新的在前）
        results.sort(key=lambda x: x.get('graded_at', ''), reverse=True)
        
        return jsonify({
            "success": True,
            "results": results,
            "count": len(results)
        })
    
    except Exception as e:
        return jsonify({"error": f"獲取結果列表時發生錯誤: {str(e)}"}), 500

@app.route('/admin/settings', methods=['GET', 'POST'])
def admin_settings():
    """後台設定管理"""
    if request.method == 'GET':
        # 返回當前設定
        return jsonify({
            "success": True,
            "settings": {
                "grading_criteria": "內容完整性、邏輯結構、語言表達、創新性",
                "max_score": 10,
                "auto_grade": True,
                "model": "vertex-ai-gemini-pro"
            }
        })
    elif request.method == 'POST':
        # 更新設定
        settings = request.json
        # 未來會儲存到資料庫或設定檔
        return jsonify({
            "success": True,
            "message": "設定已更新",
            "settings": settings
        })

@app.route('/admin/statistics', methods=['GET'])
def admin_statistics():
    """後台統計資訊"""
    try:
        results_dir = app.config['RESULTS_FOLDER']
        total_files = len([f for f in os.listdir(results_dir) if f.endswith('.json')])
        
        # 計算平均分數
        scores = []
        for filename in os.listdir(results_dir):
            if filename.endswith('.json'):
                with open(os.path.join(results_dir, filename), 'r', encoding='utf-8') as f:
                    result = json.load(f)
                    scores.append(float(result.get('score', 0)))
        
        avg_score = sum(scores) / len(scores) if scores else 0
        
        return jsonify({
            "success": True,
            "statistics": {
                "total_submissions": total_files,
                "average_score": round(avg_score, 2),
                "score_distribution": {
                    "excellent": len([s for s in scores if s >= 9]),
                    "good": len([s for s in scores if 7 <= s < 9]),
                    "fair": len([s for s in scores if 5 <= s < 7]),
                    "needs_improvement": len([s for s in scores if s < 5])
                }
            }
        })
    except Exception as e:
        return jsonify({"error": f"獲取統計資料時發生錯誤: {str(e)}"}), 500

if __name__ == '__main__':
    print("啟動 Summer Homework Backend...")
    print(f"上傳資料夾: {os.path.abspath(UPLOAD_FOLDER)}")
    print(f"結果資料夾: {os.path.abspath(RESULTS_FOLDER)}")
    print("API 端點:")
    print("  GET  /          - 健康檢查")
    print("  POST /upload    - 上傳檔案並批改")
    print("  GET  /result/<id> - 獲取特定結果")
    print("  GET  /results   - 獲取所有結果")
    
    app.run(debug=True, host='127.0.0.1', port=5000)
