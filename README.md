Dhaka Load Shedding Prediction

A Machine Learning project focused on estimating daily load shedding in Dhaka using historical electricity data.

The main goal of this project was to explore historical load shedding patterns, build regression models, compare their performance, and create a simple web application where users can enter previous load information and get an estimated prediction.

🔗 **Live Demo:** [https://dhaka-load-prediction-56jzncbqxn9qzsohcjbg2m.streamlit.app/](https://dhaka-load-prediction-56jzncbqxn9qzsohcjbg2m.streamlit.app/)

#📌 Project Overview

Load shedding is an important issue that affects daily life, businesses, education, and other activities. Understanding historical electricity patterns can help us explore how load shedding changes over time.

In this project, I used historical Dhaka electricity data to build a Machine Learning regression model that estimates load shedding in MW.

I started with data exploration and cleaning, then created time-based features, trained multiple models, evaluated their performance, and finally deployed the selected model using Streamlit.

**This is an experimental learning project, not an official electricity forecasting system.**

🎯 Project Objectives

- Explore historical Dhaka load shedding data.
- Understand load shedding patterns over time.
- Clean and prepare the dataset for Machine Learning.
- Create time-based and lag features.
- Train and compare different regression models.
- Evaluate model performance using appropriate metrics.
- Build an interactive web application using Streamlit.
- Deploy the application publicly.

#Dataset Information

The dataset contains historical electricity-related information covering:

- **Start Date:** 21 November 2019
- **End Date:** 3 August 2026
- **Original Records:** 2,428 rows
- **Original Features:** 45 columns

The target variable used in this project is:

`Dhaka_load`

It is treated as the load shedding value in MW for this project.

During data exploration, I found that the target column contained many zero values. These were retained because zero represents a recorded zero-load-shedding value in the dataset, rather than a missing value.

One missing target value was excluded from model preparation.

#Data Preparation & EDA

Before training the models, I performed a few important data preparation steps:

1. Converted the date column into datetime format.
2. Sorted the records chronologically.
3. Checked duplicate dates and missing dates.
4. Examined missing values in the target column.
5. Checked the distribution of `Dhaka_load`.
6. Retained valid zero values.
7. Created a daily date index for time-based feature engineering.
8. Prepared the final feature set for model training.

The goal was to keep the preprocessing focused on the actual prediction task.

#Feature Engineering

Since this is a time-based prediction problem, I created calendar features and lag features.

The final model used these seven features:

| Feature          | Description                               |
| ---------------- | ----------------------------------------- |
| `Day`            | Day of the month                          |
| `Month`          | Month of the year                         |
| `DayOfWeek`      | Day of the week                           |
| `Load_lag_1`     | Load from the previous day                |
| `Load_lag_2`     | Load from two days ago                    |
| `Load_lag_7`     | Load from seven days ago                  |
| `Load_rolling_7` | Average load over the previous seven days |

These features help the model use recent historical patterns along with calendar information.

I also avoided using the demand-supply gap as a model feature because it was strongly related to the target and could introduce target leakage.

Machine Learning Models

I trained and compared three approaches:

1. Baseline Model — Previous Day Load
2. Random Forest Regressor
3. XGBoost Regressor

The dataset was split chronologically into training and testing sets instead of using a random split.

- **Training Data:** 80%
- **Testing Data:** 20%

This approach helps preserve the time order of the observations.

#Model Evaluation

I used three evaluation metrics:

- **MAE (Mean Absolute Error):** Measures the average absolute prediction error.
- **RMSE (Root Mean Squared Error):** Gives more weight to larger prediction errors.
- **R² Score:** Measures how much variation in the target is explained by the model.

### Model Comparison

| Model         |   MAE |  RMSE |    R² |
| ------------- | ----: | ----: | ----: |
| Baseline      | 34.52 | 78.27 | 0.192 |
| Random Forest | 35.61 | 70.40 | 0.346 |
| XGBoost       | 36.09 | 74.41 | 0.270 |

# What I Learned from the Results

Random Forest achieved the lowest RMSE and the highest R² score among the three approaches.

However, the Baseline Model achieved a slightly lower MAE than Random Forest.

This means Random Forest performed better on some aspects of prediction, but it did not outperform the baseline on every metric.

I selected Random Forest for the Streamlit demonstration because of its better RMSE and R² results, while keeping the baseline comparison as an important reference.

## 🌐 Streamlit Web Application

After training and evaluating the models, I saved the trained Random Forest model and its feature list using Joblib.

I then developed a Streamlit application that allows users to enter:

- Prediction Date
- Previous Day Load (MW)
- Load 2 Days Ago (MW)
- Load 7 Days Ago (MW)
- Previous 7 Days Average Load (MW)

After clicking the prediction button, the application displays the estimated load shedding value in MW.

**Live Application:**
[https://dhaka-load-prediction-56jzncbqxn9qzsohcjbg2m.streamlit.app/](https://dhaka-load-prediction-56jzncbqxn9qzsohcjbg2m.streamlit.app/)

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- Seaborn
- Joblib
- Streamlit

## 📁 Project Structure

```text
dhaka-load-shedding-prediction/
│
├── app.py
├── requirements.txt
├── dhaka_load_model.pkl
├── dhaka_features.pkl
└── README.md
```

## 💻 Run the Project Locally

Follow these steps to run the application on your computer.

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/dhaka-load-shedding-prediction.git
```

**2. Navigate to the project folder**

```bash
cd dhaka-load-shedding-prediction
```

**3. Install the required libraries**

```bash
pip install -r requirements.txt
```

**4. Run the Streamlit application**

```bash
streamlit run app.py
```

The application will open in your browser.

## ⚠️ Limitations

There are some important limitations to keep in mind:

- The dataset ends on 3 August 2026, so it does not contain recent observations for a December 2026 forecast.
- The application currently requires users to enter previous load values manually.
- The prediction depends on the quality and accuracy of the entered values.
- The model may not accurately capture sudden or unusual load shedding spikes.
- The current application is an experimental demonstration, not an official forecast.

Therefore, the displayed prediction should not be treated as a guaranteed or real-time load shedding forecast.

## 🚀 Future Improvements

There are several things I would like to improve in future versions:

- Update the dataset with more recent observations.
- Automate the collection of historical electricity data.
- Improve the time-series forecasting approach.
- Perform more robust time-based model validation.
- Improve feature engineering.
- Add historical trend visualizations to the dashboard.
- Make the prediction process less dependent on manual input.

## 📚 What I Learned

Working on this project helped me understand how a Machine Learning project moves from raw data to a deployed application.

Some of the key things I practiced were:

- Data cleaning and exploratory data analysis.
- Time-based feature engineering.
- Regression model training.
- Model evaluation and comparison.
- Saving and loading trained models.
- Building a web application with Streamlit.
- Deploying a Machine Learning application publicly.

## 👨‍💻 Author

**Your Name**

GAZI

---

