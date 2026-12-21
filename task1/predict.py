import joblib
from sklearn.datasets import load_iris

model = joblib.load("model.pkl")
sample = [[5.1, 3.5, 1.4, 0.2]]   # sepal length, sepal width, petal length, petal width (cm)
result = model.predict(sample)[0]
print("Predicted flower:", load_iris().target_names[result])
