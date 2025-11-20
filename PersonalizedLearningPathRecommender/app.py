# app.py - Simple Flask backend to serve recommendations
from flask import Flask, request, jsonify, send_from_directory
import joblib
import numpy as np
import os

app = Flask(__name__, static_folder='static')
model = joblib.load('model.pkl')

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.json
    # expected fields: python, ml, web, db, goal (goal: 'job','research','internship')
    goal_map = {'job':0,'research':1,'internship':2}
    try:
        feats = [
            int(data.get('python',0)),
            int(data.get('ml',0)),
            int(data.get('web',0)),
            int(data.get('db',0)),
            goal_map.get(data.get('goal','job'),0)
        ]
    except Exception as e:
        return jsonify({'error':'Invalid input format', 'details': str(e)}), 400
    pred = model.predict([feats])[0]
    return jsonify({'recommendation': pred})

@app.route('/')
def index():
    return send_from_directory('static','index.html')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
