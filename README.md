# 🏠 House Price Prediction using Regression Models

## 📌 Project Overview

This project builds a Machine Learning system to predict house prices based on property features such as area, number of bedrooms, bathrooms, and age of the property. It demonstrates a complete end-to-end ML workflow along with an interactive Streamlit dashboard.

---

## 🎯 Problem Statement

Real estate pricing is complex and often inconsistent. This project solves the problem by creating a data-driven model that predicts house prices accurately using regression techniques.

---

## 💡 Industry Relevance

* 🏦 Banks: Loan risk evaluation
* 🏘️ Real Estate Platforms: Price estimation
* 📊 Investors: Identify profitable properties
* 🧑‍💼 Brokers: Faster decision-making

---

## ⚙️ Tech Stack

* Python
* Pandas, NumPy
* Matplotlib, Seaborn
* Scikit-learn
* Streamlit

---

## 📂 Project Structure

```
House-Price-Prediction/
│
├── data/            # Dataset files
├── notebooks/       # Jupyter notebooks (EDA)
├── src/             # Source code
├── models/          # Trained models
├── outputs/         # Graphs & results
├── images/          # Screenshots
├── app.py           # Streamlit dashboard
├── main.py          # ML pipeline script
├── requirements.txt
└── README.md
```

---

## 📊 Features Used

* Area (sq ft)
* Bedrooms
* Bathrooms
* Property Age

---

## 🤖 Models Implemented

* Linear Regression
* Random Forest Regressor

---

## 📈 Model Evaluation

* Mean Absolute Error (MAE)
* Root Mean Squared Error (RMSE)
* R² Score

Random Forest generally performs better due to its ability to capture non-linear relationships.

---

## 🚀 How to Run the Project

### 1️⃣ Clone Repository

```bash
git clone https://github.com/nasiruddincore/house-price-prediction-regression-dashboard.git
cd house-price-prediction-regression-dashboard
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### 3️⃣ Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### ▶️ Run ML Script

```bash
python main.py
```

---

### 📊 Run Streamlit Dashboard

```bash
streamlit run app.py
```

---

## 🧪 Sample Prediction

Input:

* Area: 2000 sq ft
* Bedrooms: 3
* Bathrooms: 2
* Age: 5 years

Output:

```
Predicted Price: ₹XX,XX,XXX
```

---

## 📷 Screenshots to Add

* Dataset preview
* Correlation heatmap
* Actual vs Predicted graph
* Model evaluation output
* Streamlit dashboard UI

(Add images inside `/images` folder and link here)

---

## 📚 Learning Outcomes

* Data preprocessing & feature engineering
* Regression modeling
* Model evaluation techniques
* Data visualization
* Building interactive dashboards

---

## 🔮 Future Improvements

* Add real-world dataset (Kaggle)
* Deploy using Streamlit Cloud
* Add location-based prediction
* Integrate FastAPI backend

---

## 👨‍💻 Author

**Nasir Uddin**

