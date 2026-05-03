# ☕ Coffee Purchase Prediction Data Science Final

## Authors
Logan Clevenger  
Edith Gholson  
CPSC 222 – Gonzaga University (Spring 2026)

---

## Overview
This project analyzes personal Zagcard transaction data to identify patterns in coffee purchases. The goal is to predict whether a transaction is a coffee purchase using machine learning.

---

## Dataset
- Two CSV files: Logan and Edith transaction data  
- Includes date, time, location, amount, and engineered features  
- Additional table used for weekend/weekday mapping  

---

## Data Preparation
- Removed unnecessary columns (e.g., `source_pdf`)  
- Standardized location names  
- Created features: `hour`, `is_weekend`, `together`, `is_coffee`  
- Dropped `remaining_balance_usd` due to inconsistencies  

---

## Models
- k-Nearest Neighbors (kNN)  
- Decision Tree  

Features used:
- hour, is_weekend, together, amount_usd  
Target:
- is_coffee  

---

## Results
- kNN performed better (~0.77 accuracy)  
- Decision Tree slightly lower (~0.71)  
- kNN better at finding coffee purchases; tree more conservative  

---

## How to Run
```bash
pip install pandas matplotlib scikit-learn scipy
jupyter notebook