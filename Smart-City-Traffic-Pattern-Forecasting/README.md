# 🚦 Smart City Traffic Pattern Forecasting

A Machine Learning project that forecasts traffic volume at smart city junctions using historical traffic data. The project applies data preprocessing, exploratory data analysis (EDA), feature engineering, and multiple regression models to accurately predict vehicle traffic patterns.

---

## 📌 Project Overview

Traffic congestion is a major challenge in modern cities. Accurate traffic forecasting helps governments and city planners optimize road infrastructure, improve traffic management, and reduce congestion.

This project develops a Machine Learning model to predict vehicle traffic at four city junctions using historical traffic data. Multiple regression algorithms are trained and evaluated, with **Random Forest Regressor** selected as the best-performing model.

---

## 🎯 Objectives

* Analyze historical traffic data.
* Perform data preprocessing and cleaning.
* Engineer time-based features.
* Explore traffic trends through visualization.
* Train multiple Machine Learning regression models.
* Compare model performance using evaluation metrics.
* Predict traffic volume for unseen data.
* Save the trained model for future use.

---

# 📂 Project Structure

```text
Smart-City-Traffic-Pattern-Forecasting/
│
├── datasets/
│   ├── train.csv
│   ├── test.csv
│   ├── train_clean.csv
│   ├── traffic_predictions.csv
│   └── final_prediction_dataset.csv
│
├── notebooks/
│   ├── 01_Data_Analysis.ipynb
│   ├── 02_Model_Training.ipynb
│   └── 03_Prediction.ipynb
│
├── model/
│   └── traffic_forecasting_model.pkl
│
├── images/
│
├── report/
│   └── Project_Report.pdf
│
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

# 📊 Dataset

The dataset contains historical traffic observations collected from four city junctions.

### Features

| Feature  | Description                          |
| -------- | ------------------------------------ |
| DateTime | Date and Time                        |
| Junction | Junction Number                      |
| Vehicles | Number of Vehicles (Target Variable) |
| ID       | Unique Record ID                     |

### Engineered Features

* Year
* Month
* Day
* Hour
* Minute
* DayOfWeek
* Week
* Quarter
* IsWeekend

---

# ⚙️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Joblib
* Jupyter Notebook
* Visual Studio Code
* GitHub

---

# 📈 Exploratory Data Analysis

The project includes several visualizations to understand traffic behavior:

* Vehicle Distribution
* Traffic by Junction
* Hourly Traffic Pattern
* Day-wise Traffic Analysis
* Monthly Traffic Analysis
* Correlation Heatmap

---

# 🤖 Machine Learning Models

The following regression algorithms were implemented:

* Linear Regression
* Decision Tree Regressor
* Gradient Boosting Regressor
* Random Forest Regressor ✅

---

# 📊 Model Performance

| Model             |      MAE |     RMSE |  R² Score |
| ----------------- | -------: | -------: | --------: |
| **Random Forest** | **2.38** | **3.54** | **0.969** |
| Decision Tree     |     3.07 |     4.59 |     0.948 |
| Gradient Boosting |     4.03 |     6.33 |     0.902 |
| Linear Regression |     9.58 |    12.69 |     0.605 |

**Best Model:** Random Forest Regressor

---

# 🚀 Workflow

```text
Historical Dataset
        │
        ▼
Data Cleaning
        │
        ▼
Feature Engineering
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Model Training
        │
        ▼
Model Evaluation
        │
        ▼
Best Model Selection
        │
        ▼
Traffic Prediction
        │
        ▼
Prediction CSV
```

---

# 📁 Outputs

* Cleaned Dataset
* Trained Random Forest Model
* Traffic Prediction CSV
* Feature Importance Visualization
* Actual vs Predicted Plot
* Residual Distribution Plot

---

# 📈 Results

The Random Forest Regressor achieved the highest predictive performance with:

* **R² Score:** 0.969
* **RMSE:** 3.54
* **MAE:** 2.38

The trained model was saved as:

```text
model/traffic_forecasting_model.pkl
```

---

# 🔮 Future Enhancements

* Real-time Traffic Prediction
* Deep Learning (LSTM)
* Weather Data Integration
* Holiday & Event Prediction
* Smart City Dashboard
* Flask/FastAPI Deployment
* Google Maps Integration

---

# 👨‍💻 Author

**Lingeshwaran E**

**B.Tech – Artificial Intelligence & Data Science**

📧 [lingu2906@gmail.com](mailto:lingu2906@gmail.com)

---

# 📜 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you found this project useful, consider giving it a **⭐ Star** on GitHub!
