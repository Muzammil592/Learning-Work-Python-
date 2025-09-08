import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import precision_score, recall_score, f1_score, accuracy_score
import matplotlib.pyplot as plt

np.random.seed(42)
nsamples = 120

data = {
    'CustomerID': range(1, nsamples + 1),
    'Age': np.random.randint(18, 81, nsamples),
    'ContractType': np.random.choice([0, 1, 2], nsamples),
    'Tenure': np.random.randint(1, 73, nsamples),
    'MonthlyCharges': np.random.uniform(20, 120, nsamples),
    'TechSupport': np.random.choice([0, 1], nsamples),
    'InternetService': np.random.choice([0, 1], nsamples),
}

data['TotalCharges'] = data['Tenure'] * data['MonthlyCharges']
data['Churn'] = np.random.choice([0, 1], nsamples, p=[0.8, 0.2])

df = pd.DataFrame(data)

X = df[['Age', 'ContractType', 'Tenure', 'MonthlyCharges', 'TotalCharges', 'TechSupport', 'InternetService']]
y = df['Churn']

scaler = StandardScaler()
X[['Age', 'Tenure', 'MonthlyCharges', 'TotalCharges']] = scaler.fit_transform(X[['Age', 'Tenure', 'MonthlyCharges', 'TotalCharges']])

Xtrain, Xtest, ytrain, ytest = train_test_split(X, y, test_size=0.2, random_state=42)

knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(Xtrain, ytrain)

ypred = knn.predict(Xtest)

precision = precision_score(ytest, ypred)
recall = recall_score(ytest, ypred)
f1 = f1_score(ytest, ypred)
accuracy = accuracy_score(ytest, ypred)

print("Model Evaluation Metrics:")
print(f"Precision: {precision:.2f}")
print(f"Recall: {recall:.2f}")
print(f"F1-Score: {f1:.2f}")
print(f"Accuracy: {accuracy:.2f}")

kvalues = range(1, 21)
accuracyScores = []

for k in kvalues:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(Xtrain, ytrain)
    accuracyScores.append(knn.score(Xtest, ytest))

plt.figure(figsize=(10, 6))
plt.plot(kvalues, accuracyScores, marker='o')
plt.xlabel('Number of Neighbors (k)')
plt.ylabel('Accuracy')
plt.title('KNN Accuracy vs. Number of Neighbors')
plt.grid()
plt.show()
