# 💳 Fraud Detection in Mobile Financial Transactions

## 📌 Project Overview
This project aims to develop a machine learning-based fraud detection system for mobile financial transactions. The objective is to build a model that accurately identifies fraudulent transactions in real time, thereby enhancing security, minimizing financial losses, and uncovering key patterns of fraudulent activity.

---

## 🧠 Problem Statement
To predict whether a given transaction is fraudulent (**IsFraud = 1**) or not (**IsFraud = 0**) using a supervised machine learning approach.

---

## 📊 Dataset Overview
Features in the dataset:
- **Step**: Time step of the transaction  
- **Type**: Type of transaction (e.g., CASH_OUT, TRANSFER)  
- **Amount**: Transaction amount  
- **NameOrig**: Sender ID  
- **OldBalanceOrig, NewBalanceOrig**: Sender's balance before and after transaction  
- **NameDest**: Receiver ID  
- **OldBalanceDest, NewBalanceDest**: Receiver's balance before and after transaction  
- **Target**: IsFraud – whether the transaction is fraudulent (1) or not (0)  

---

## 📈 Exploratory Data Analysis (EDA)

### 1. Target Variable Imbalance – *IsFraud*
- The dataset is highly imbalanced, with fraudulent transactions being a small fraction compared to non-fraudulent ones.  
- This imbalance is typical in fraud detection problems and must be handled carefully.  

**📌 Observation:**  
A simple accuracy score can be misleading, so metrics like **precision, recall, and ROC-AUC** were emphasized.

---

### 2. Transaction Type Distribution
- The **Type** feature includes: `CASH_IN, CASH_OUT, TRANSFER, DEBIT, PAYMENT`.  

**📌 Insight:**  
Fraudulent activity is mostly concentrated in **TRANSFER** and **CASH_OUT** types.

---

### 3. Transaction Type vs. Fraud Analysis
- Nearly all fraudulent transactions occur in **TRANSFER** and **CASH_OUT**.  
- Other types show zero or negligible fraud cases.  

**📌 Business Insight:**  
Tighter fraud-detection checks can be applied specifically on **TRANSFER** and **CASH_OUT** transactions.

---

### 4. Outlier Analysis
- Features such as **Amount, OldBalanceOrig, NewBalanceOrig, OldBalanceDest, NewBalanceDest** contain extreme values.  
- Outliers often represent actual fraud signals.  

**📌 Important Note:**  
Outliers were **not removed** to preserve fraud signals.

---

### 5. Other Observations
- Some users (NameOrig, NameDest) repeatedly appear in suspicious transactions.  
- High-value transactions without proper balance changes on the receiver side may indicate fraud.  

---

## 🧠 Why EDA Matters in Fraud Detection
- Identifies features that best distinguish fraudulent behavior.  
- Ensures preprocessing steps (feature selection, scaling, transformations) are data-driven.  

---

## 🧹 Data Preprocessing
- No missing value imputation required (dataset was clean).  
- No categorical encoding required for `Type`.  
- All records retained to preserve fraud signals.  
- **Outliers retained**.  
- **Train-Test Split**: 80% training, 20% testing.  
- **Feature Scaling**: Robust Scaler (resilient to outliers).  

---

## 🤖 Model Building
Three ML classifiers were trained and evaluated:  
- Logistic Regression  
- Random Forest Classifier  
- Gradient Boosting Classifier  

✅ **Best Model: Random Forest Classifier**

---

## 🧪 Model Evaluation Metrics

| Metric       | Random Forest (Best Model) |
|--------------|-----------------------------|
| Precision    | 99.55% – Very few false positives |
| Recall       | 96.09% – Catches most frauds |
| ROC-AUC      | 99.50% – Excellent discriminatory power |

### Confusion Matrix (Random Forest)
- True Negatives (TN): 1997  
- False Positives (FP): 1  
- False Negatives (FN): 9  
- True Positives (TP): 221  

---

## 💰 Financial Impact Analysis
**Assumptions:**  
- Recovering a fraud saves ₹5000  
- Missing a fraud causes a loss of ₹10,000  

**Impact:**  
- Total Recovery: ₹11,05,000  
- Total Loss: ₹90,000  
- **Net Impact: ✅ ₹10,15,000 (Profit)**  

🔍 The model is financially effective, detecting most frauds and minimizing loss.  

---

## ✅ Conclusion
- Machine learning, particularly **Random Forest**, is highly effective in detecting fraud.  
- High precision, recall, and ROC-AUC make it practically useful.  
- Significant financial value with potential savings over **₹10 lakh**.  

---

## 💼 Business Questions Addressed
**Q1. How accurately can fraud be detected?**  
Ans: Precision 99.55%, Recall 96.09%, ROC-AUC 99.50%  

**Q2. What is the financial benefit of the model?**  
Ans: Net savings of **₹10,15,000**  

**Q3. Can the model be trusted in real-world deployment?**  
Ans: Yes, reliable and impactful.  

---

## 📌 Author
**Mohammed Adil Ansari**