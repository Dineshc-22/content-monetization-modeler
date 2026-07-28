# 💰 Content Monetization Modeler

## 📌 Project Overview

Content Monetization Modeler is a Machine Learning project that predicts YouTube ad revenue based on video performance metrics such as views, likes, comments, watch time, video length, and subscribers.

The project includes data preprocessing, exploratory data analysis (EDA), feature engineering, regression model comparison, and a Streamlit web application for interactive revenue prediction.

---

## 🎯 Problem Statement

As video creators and media companies increasingly rely on YouTube for income, predicting potential ad revenue becomes essential for business planning and content strategy.

This project builds and evaluates multiple regression models to accurately estimate YouTube ad revenue and provides a simple Streamlit application for interactive predictions.

---

## 📊 Dataset Information

- **Dataset Name:** YouTube Monetization Modeler
- **Format:** CSV
- **Rows:** ~122,000
- **Target Variable:** `ad_revenue_usd`

### Features

- video_id
- date
- views
- likes
- comments
- watch_time_minutes
- video_length_minutes
- subscribers
- category
- device
- country
- ad_revenue_usd

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

---

## 📈 Project Workflow

1. Data Loading
2. Data Cleaning
3. Handling Missing Values
4. Removing Duplicate Records
5. Exploratory Data Analysis (EDA)
6. Feature Engineering
7. Feature Scaling
8. Model Building
9. Model Evaluation
10. Streamlit App Development

---

## 🤖 Machine Learning Models

The following regression models were trained and compared:

- Linear Regression
- Ridge Regression
- Lasso Regression
- Random Forest Regressor
- Gradient Boosting Regressor

### Best Performing Model

**Lasso Regression**

---

## 📊 Evaluation Metrics

The models were evaluated using:

- R² Score
- Root Mean Squared Error (RMSE)
- Mean Absolute Error (MAE)

---

## 📱 Streamlit Application

The Streamlit application allows users to:

- Predict YouTube Ad Revenue
- View Revenue Distribution
- Analyze Average Revenue by Category
- View Top Revenue-Generating Videos

---

## 📂 Project Structure

```
Content-Monetization-Modeler/
│
├── app.py
├── Content_Monetization_Modeler.ipynb
├── cleaned_youtube_dataset.csv
├── youtube_ad_revenue_dataset.csv
├── simple_lasso_model.pkl
├── simple_scaler.pkl
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Dineshc-22/content-monetization-modeler.git
```

Navigate to the project folder:

```bash
cd content-monetization-modeler
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

---

## 📌 Key Features

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Multiple Regression Models
- Model Comparison
- Interactive Streamlit Dashboard
- Revenue Prediction
  
---

## 👨‍💻 Author

**Data Science Student at GUVI**

---

## 📄 License

This project was developed for learning and educational purposes.
