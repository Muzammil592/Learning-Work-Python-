import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder

np.random.seed(42)

numSamples = 20
houseArea = np.random.randint(500, 5000, numSamples)
numBedrooms = np.random.randint(1, 6, numSamples)
houseLocation = np.random.choice([0, 1], size=numSamples)
priceClass = np.random.choice([0, 1, 2], size=numSamples, p=[0.4, 0.4, 0.2])

houseData = pd.DataFrame({
    "Area": houseArea,
    "Bedrooms": numBedrooms,
    "Location": houseLocation,
    "PriceCategory": priceClass
})

houseData.to_csv("house_price_classification.csv", index=False)

features = houseData[['Area', 'Bedrooms', 'Location']]
target = houseData['PriceCategory']

scaler = StandardScaler()
scaledFeatures = scaler.fit_transform(features)

labelEncoder = LabelEncoder()
encodedTarget = labelEncoder.fit_transform(target)

testSplitRatio = 0.2
randomSeed = 42

XTrain, XTest, yTrain, yTest = train_test_split(
    scaledFeatures, encodedTarget, test_size=testSplitRatio, random_state=randomSeed
)

knnModel = KNeighborsClassifier(n_neighbors=5)
knnModel.fit(XTrain, yTrain)

predictedTarget = knnModel.predict(XTest)

print(classification_report(yTest, predictedTarget, target_names=['Low', 'Medium', 'High']))

houseData['PriceCategoryEncoded'] = encodedTarget

plt.figure(figsize=(10, 6))
for category, color, label in zip(range(3), ['red', 'purple', 'cyan'], ['Low', 'Medium', 'High']):
    categoryData = houseData[houseData['PriceCategoryEncoded'] == category]
    plt.scatter(categoryData['Area'], categoryData['Bedrooms'], label=label, alpha=0.6, color=color)

plt.title('Area vs Bedrooms by Price Category', fontsize=14)
plt.xlabel('Area (sq ft)', fontsize=12)
plt.ylabel('Number of Bedrooms', fontsize=12)
plt.legend()
plt.grid(True)
plt.show()
