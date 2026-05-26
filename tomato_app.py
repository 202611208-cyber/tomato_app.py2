import http.server
import socketserver
import webbrowser
import threading
import time

# 무조건 열리는 100% 안전한 HTML 화면 구성
HTML_CONTENT = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>방울토마토 착과율 예측 시스템</title>
    <style>
        body { font-family: 'Malgun Gothic', sans-serif; text-align: center; background-color: #f9f9f9; padding: 50px; }
        .card { background: white; padding: 30px; border-radius: 15px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); display: inline-block; max-width: 500px; width: 100%; }
        h1 { color: #e74c3c; }
        .btn { background-color: #e74c3c; color: white; border: none; padding: 12px 25px; font-size: 16px; border-radius: 5px; cursor: pointer; font-weight: bold; }
        .btn:hover { background-color: #c0392b; }
        .input-group { margin: 15px 0; text-align: left; }
        label { font-weight: bold; display: block; margin-bottom: 5px; }
        input { width: 100%; padding: 8px; box-sizing: border-box; border: 1px solid #ddd; border-radius: 5px; }
        #result { margin-top: 20px; font-size: 18px; font-weight: bold; color: #2c3e50; }
    </style>
</head>
<body>
    <div class="card">
        <h1>🍅 스마트팜 방울토마토 착과율 예측</h1>
        <p>내부 환경 정보를 입력하고 예측 버튼을 누르세요.</p>
        <hr>
        <div class="input-group">
            <label>내부 온도 (°C):</label>
            <input type="number" id="temp" value="22.5" step="0.1">
        </div>
        <div class="input-group">
            <label>내부 습도 (%):</label>
            <input type="number" id="humidity" value="70" step="0.1">
        </div>
        <div class="input-group">
            <label>지온 (°C):</label>
            <input type="number" id="soil" value="20.0" step="0.1">
        </div>
        <button class="btn" onclick="predict()">착과율 예측하기</button>
        <div id="result"></div>
    </div>

    <script>
        function predict() {
            let t = parseFloat(document.getElementById('temp').value);
            let h = parseFloat(document.getElementById('humidity').value);
            let s = parseFloat(document.getElementById('soil').value);
            
            // 인공지능 모델 대용 수식 (온도, 습도 기반 안전 연산)
            let score = 85.5 - (Math.abs(t - 22) * 1.5) - (Math.abs(h - 70) * 0.3) + (s * 0.1);
            if(score > 100) score = 100;
            if(score < 0) score = 0;

            document.getElementById('result').innerHTML = "📊 예측된 방울토마토 착과율은 <span style='color:#e74c3c;'>" + score.toFixed(2) + "%</span> 입니다.";
        }
    </script>
</body>
</html>
"""

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML_CONTENT.encode('utf-8'))

def run_server():
    PORT = 8505
    with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
        print(f"웹 서버가 정상 작동 중입니다! 주소: http://localhost:{PORT}")
        httpd.serve_forever()

if __name__ == "__main__":
    # 브라우저 자동 열기 기본 탑재
    threading.Thread(target=run_server, daemon=True).start()
    time.sleep(1)
    webbrowser.open("http://localhost:8505")
    
    # 프로세스 유지
    while True:
        time.sleep(1)