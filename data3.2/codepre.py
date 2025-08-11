import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

# Load dataset
df = pd.read_csv('diabetes.csv')

# Basic info
print(df.info())
print(df.shape)
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Check BMI = 0 count
print("BMI count with 0 value:", df[df['BMI'] == 0].shape[0])

# Features and target
X = df.drop(columns='Outcome', axis=1)
y = df['Outcome']

print(X.head())
print(y.head())
