from flask import Flask, jsonify
import time

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Статическая страница API (должна кэшироваться)</h1>"

@app.route('/api/time')
def dynamic_time():
    # Имитируем медленную обработку на сервере
    time.sleep(1)  # Задержка в 1 секунду!
    return jsonify({
        "current_time": "2026-11-26T12:00:00",
        "data": "Это динамический ответ с задержкой"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
