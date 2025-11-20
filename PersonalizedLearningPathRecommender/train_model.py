# train_model.py
# Train the simple recommender model (Decision Tree) using sample_data.csv
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib
df = pd.read_csv('data/sample_data.csv')
X = df[['python','ml','web','db','goal']].values
y = df['path'].values
clf = DecisionTreeClassifier(max_depth=4, random_state=42)
clf.fit(X,y)
joblib.dump(clf, 'model.pkl')
print('Model trained and saved as model.pkl')
