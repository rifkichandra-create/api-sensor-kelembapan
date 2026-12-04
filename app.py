from flask import Flask, jsonify

app = Flask(__name__)

# Data sensor kelembapan
data_sensor = [
    {"id": 1, "kelembapan": 45},
    {"id": 2, "kelembapan": 58},
    {"id": 3, "kelembapan": 67},
    {"id": 4, "kelembapan": 74},
    {"id": 5, "kelembapan": 82}
]

# Endpoint GET /sensor
@app.get("/sensor")
def get_sensor():
    return jsonify(data_sensor)

# Menjalankan server Flask
if __name__ == "__main__":
    app.run(debug=True)