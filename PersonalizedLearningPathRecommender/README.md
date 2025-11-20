# Personalized Learning Path Recommender

This is a simple demo project that recommends a personalized learning path based on skill levels and user goals.

## What is included
- `data/sample_data.csv` - sample dataset used for training
- `train_model.py` - script to train a Decision Tree model and save `model.pkl`
- `model.pkl` - pre-trained model (already included)
- `app.py` - Flask backend exposing `/recommend` endpoint
- `static/index.html` - simple frontend to try recommendations
- `requirements.txt` - Python dependencies

## How to run (locally)
1. Create a virtual environment:
   ```
   python3 -m venv venv
   source venv/bin/activate       # Linux/Mac
   venv\Scripts\activate        # Windows
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. (Optional) Re-train model:
   ```
   python train_model.py
   ```
4. Start the Flask app:
   ```
   python app.py
   ```
5. Open your browser at `http://localhost:5000/` and try the recommender.

## How it works (brief)
- The model is a Decision Tree trained on a small synthetic dataset.
- Inputs: skill levels for Python, ML, Web, DB (0-5) and a goal (job/research/internship).
- Output: a label representing a recommended learning path (e.g., 'Machine Learning Engineer').

## Notes
- This is a demo starter project. Replace the dataset with real user data and improve the model for production usage.
- Server uses a pickle model; ensure security considerations before deploying publicly.

Prepared for Ramani.
