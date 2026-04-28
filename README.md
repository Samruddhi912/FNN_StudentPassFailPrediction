# 🎓 Student Pass/Fail Prediction using Feedforward Neural Network (FNN)

## 📌 Problem Statement

The objective of this project is to predict whether a student will **Pass or Fail** based on:

- Study Hours  
- Attendance  
- Assignment Score  

### ✔ Why Feedforward Neural Network?

A Feedforward Neural Network (FNN) is suitable because:

- Input features are fixed  
- Output is a prediction (classification)  
- Data flows in one direction (input → hidden → output)  
- No loops or memory involved  

---

## 🧠 Network Architecture

### 🔹 Input Layer
- Study Hours  
- Attendance  
- Assignment Score  

### 🔹 Hidden Layer
- Learns patterns from student data  

### 🔹 Output Layer
- Predicts result:
  - **1 → Pass**
  - **0 → Fail**

---

## 📥 Input and Output

### 🔹 Inputs:
- Study Hours per day  
- Attendance percentage  
- Assignment marks  

### 🔹 Output:
- Pass (1) or Fail (0)  

---

## 📊 Sample Dataset

| Study Hours | Attendance | Assignment Score | Result |
|------------|------------|------------------|--------|
| 1          | 40         | 30               | 0      |
| 2          | 50         | 35               | 0      |
| 3          | 60         | 40               | 0      |
| 4          | 65         | 50               | 1      |
| 5          | 70         | 55               | 1      |
| 6          | 75         | 65               | 1      |
| 7          | 80         | 70               | 1      |
| 2          | 45         | 25               | 0      |
| 8          | 90         | 85               | 1      |
| 1          | 35         | 20               | 0      |

---

## 🔄 FNN Workflow

### Step 1: Input Layer
Student data is fed into the network.

### Step 2: Hidden Layer
- Computes weighted sums  
- Applies activation functions  

### Step 3: Output Layer
- Produces prediction:
  - Near **1 → Pass**
  - Near **0 → Fail**

### Step 4: Loss Calculation
- Measures prediction error  

### Step 5: Backpropagation
- Updates weights to minimize error  

---

## ⚙️ Technologies Used

- Python  
- Scikit-learn  
- MLPClassifier (Feedforward Neural Network)  
- StandardScaler  

---

## 🚀 Model Workflow

1. Data Collection  
2. Data Preprocessing (Scaling)  
3. Train-Test Split  
4. Model Training using FNN  
5. Prediction  
6. Model Evaluation  

---

## 📈 Evaluation Metrics

- Accuracy  
- Confusion Matrix  
- Precision & Recall  

---

## 🔍 Example Prediction

```python
Input: [5, 75, 60]
Output: 1 (Pass)
