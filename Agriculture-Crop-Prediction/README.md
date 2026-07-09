# 🌾 Agriculture Crop Prediction

Machine Learning project for predicting agriculture crop yield using cultivation and production cost data from India.

---

## 📌 Project Objective

To predict crop yield based on:

- Crop Type
- State
- Cost of Cultivation (A2+FL)
- Cost of Cultivation (C2)
- Cost of Production (C2)

using Machine Learning techniques.

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-Learn
- Joblib
- Jupyter Notebook

---

## 📂 Project Structure

```text
Agriculture-Crop-Prediction/
│
├── data/
├── images/
├── models/
├── notebooks/
├── reports/
├── src/
├── README.md
└── LICENSE
```

---

## 📊 Exploratory Data Analysis

### Crop Count

![Crop Count](images/Crop%20count.png)

### State Count

![State Count](images/State%20Count%20checcking.png)

### Yield Distribution

![Yield Distribution](images/yeild%20Distribution.png)

### Cost of Cultivation vs Yield

![Cost vs Yield](images/Cultivation%20Vs%20Yield.png)

---

## 🧹 Data Preprocessing

- Checked missing values
- Removed duplicates
- Cleaned column names
- Encoded categorical variables
- Split dataset into training and testing sets

---

## 🤖 Model Used

Random Forest Regressor

```python
RandomForestRegressor(
    n_estimators=100,
    random_state=42
)
```

---

## 📈 Model Performance

| Metric | Value |
|----------|----------|
| Mean Absolute Error | 28.43 |
| R² Score | 0.946 |

---

## 🔮 Sample Prediction

Input:

```python
{
 "Crop": 0,
 "State": 11,
 "Cultivation_A2FL": 15000,
 "Cultivation_C2": 25000,
 "Production_C2": 2000
}
```

Output:

```text
Predicted Yield: 10.6778
```

---

## 📷 Prediction Output

![Prediction Output](images/PREDICTION%20OUTPUT.png)

---

## 👨‍💻 Author

Lingeshwaran E

B.Tech Artificial Intelligence and Data Science

RMK College of Engineering and Technology

---

## 📜 License

This project is for educational and internship purposes.