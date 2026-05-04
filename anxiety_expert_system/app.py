# app.py
# Flask Web Application untuk Sistem Pakar Diagnosis Gangguan Kecemasan

from flask import Flask, render_template, request, jsonify
from expert_system_cf import diagnose, symptoms_list, cf_user_map

app = Flask(__name__)


@app.route('/')
def index():
    """Menampilkan halaman utama form diagnosis"""
    return render_template('index.html', symptoms=symptoms_list)


@app.route('/diagnose', methods=['POST'])
def diagnose_route():
    """Endpoint API untuk melakukan diagnosis"""
    data = request.json
    user_input = {}
    for code in symptoms_list:
        raw = str(data.get(code, "0"))
        user_input[code] = cf_user_map.get(raw, 0.0)
    results = diagnose(user_input)
    return jsonify(results)


if __name__ == '__main__':
    app.run(debug=True)
