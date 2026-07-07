# ==========================================
# CDACC AI Practical Assessment 3 (2026)
# Student Pass/Fail Classification
# K-Nearest Neighbours (KNN) and Naïve Bayes
# ==========================================

# ==========================
# Task 2: Import Libraries
# ==========================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix

# ===================================
# Task 3: Create Dataset (Dictionary)
# ===================================

data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8, 1.5, 3.5],
    "Result": ["Fail", "Fail", "Fail", "Pass", "Pass",
               "Pass", "Pass", "Pass", "Fail", "Fail"]
}

df = pd.DataFrame(data)

# ==========================
# Display Dataset
# ==========================

print("========== DATASET ==========")
print(df)

# ==========================
# Check Missing Values
# ==========================

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Handle missing values if any

df = df.dropna()

# ==========================
# Summary Statistics
# ==========================

print("\n========== SUMMARY ==========")
print(df.describe())

# ==========================
# Visualization
# ==========================

# Encode Result temporarily for plotting

temp = LabelEncoder()
plot_result = temp.fit_transform(df["Result"])

plt.scatter(df["Study_Hours"], plot_result)

plt.title("Study Hours vs Result")
plt.xlabel("Study Hours")
plt.ylabel("Result (0=Fail,1=Pass)")

plt.show()

# ==========================
# Encode Pass/Fail
# ==========================

encoder = LabelEncoder()

df["Result"] = encoder.fit_transform(df["Result"])

print("\nEncoded Dataset")
print(df)

# ==========================
# Split Dataset
# ==========================

X = df[["Study_Hours"]]
y = df["Result"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42
)

# ==========================
# KNN Model
# ==========================

knn = KNeighborsClassifier(n_neighbors=3)

knn.fit(X_train, y_train)

prediction_knn = knn.predict([[6.5]])

print("\n========== KNN Prediction ==========")

if prediction_knn[0] == 1:
    print("Student studying 6.5 hours: PASS")
else:
    print("Student studying 6.5 hours: FAIL")

# ==========================
# KNN Accuracy
# ==========================

knn_test = knn.predict(X_test)

knn_accuracy = accuracy_score(y_test, knn_test)

print("\nKNN Accuracy =", round(knn_accuracy * 100, 2), "%")

# ==========================
# Naive Bayes
# ==========================

nb = GaussianNB()

nb.fit(X_train, y_train)

prediction_nb = nb.predict([[6.5]])

print("\n========== Naive Bayes Prediction ==========")

if prediction_nb[0] == 1:
    print("Student studying 6.5 hours: PASS")
else:
    print("Student studying 6.5 hours: FAIL")

# ==========================
# Naive Bayes Accuracy
# ==========================

nb_test = nb.predict(X_test)

nb_accuracy = accuracy_score(y_test, nb_test)

print("\nNaive Bayes Accuracy =", round(nb_accuracy * 100, 2), "%")

# ==========================
# Compare Models
# ==========================

comparison = pd.DataFrame({
    "Model": ["KNN", "Naive Bayes"],
    "Accuracy": [
        round(knn_accuracy * 100, 2),
        round(nb_accuracy * 100, 2)
    ]
})

print("\n========== MODEL COMPARISON ==========")
print(comparison)

# ==========================
# Confusion Matrices
# ==========================

print("\n========== KNN CONFUSION MATRIX ==========")
print(confusion_matrix(y_test, knn_test))

print("\n========== NAIVE BAYES CONFUSION MATRIX ==========")
print(confusion_matrix(y_test, nb_test))

# ==================================================
# Additional Feature (Attendance Rate)
# ==================================================

df["Attendance_Rate"] = [
    40,
    55,
    60,
    70,
    75,
    80,
    90,
    95,
    50,
    65
]

print("\n========== UPDATED DATASET ==========")
print(df)

# ==========================
# Train New KNN Model
# ==========================

X2 = df[["Study_Hours", "Attendance_Rate"]]
y2 = df["Result"]

X2_train, X2_test, y2_train, y2_test = train_test_split(
    X2,
    y2,
    test_size=0.30,
    random_state=42
)

knn2 = KNeighborsClassifier(n_neighbors=3)

knn2.fit(X2_train, y2_train)

prediction2 = knn2.predict([[6.5, 80]])

print("\n========== MULTIVARIATE PREDICTION ==========")

if prediction2[0] == 1:
    print("Prediction: PASS")
else:
    print("Prediction: FAIL")

# ==========================
# User Interaction
# ==========================

print("\n========== USER PREDICTION ==========")

# Determine better-performing model
if knn_accuracy >= nb_accuracy:
    better_model = knn2
    print("Using Better Model: KNN")
else:
    better_model = nb
    print("Using Better Model: Naive Bayes")


def predict_student():
    hours = float(input("Enter Study Hours: "))
    attendance = float(input("Enter Attendance Rate (%): "))

    if better_model == knn2:
        result = better_model.predict([[hours, attendance]])
    else:
        result = better_model.predict([[hours]])

    if result[0] == 1:
        print("Predicted Result: PASS")
    else:
        print("Predicted Result: FAIL")


predict_student()