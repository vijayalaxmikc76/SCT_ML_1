🏠 House Price Prediction using Linear Regression

📌 Overview
This project implements a **Linear Regression** model to predict house prices based on key features such as **square footage, number of bedrooms, and number of bathrooms**. The model is trained using the Kaggle House Prices dataset and demonstrates the fundamentals of supervised machine learning.

🎯 Objective
The objective of this project is to:
- Understand the basics of Linear Regression.
- Perform data preprocessing and feature selection.
- Train a machine learning model for price prediction.
- Evaluate the model using performance metrics.
- Visualize the relationship between actual and predicted prices.

🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

📂 Dataset
The dataset used is the **House Prices - Advanced Regression Techniques** dataset from Kaggle.

Features used:
- `GrLivArea` (Ground Living Area in square feet)
- `BedroomAbvGr` (Number of bedrooms)
- `FullBath` (Number of full bathrooms)

Target:
- `SalePrice`

Project Workflow

1. Load the dataset.
2. Select relevant features.
3. Handle missing values.
4. Split the dataset into training and testing sets.
5. Train a Linear Regression model.
6. Make predictions.
7. Evaluate the model using:
   - Mean Absolute Error (MAE)
   - Mean Squared Error (MSE)
   - R² Score
8. Visualize Actual vs Predicted house prices.

📊 Evaluation Metrics

The model is evaluated using:

- **Mean Absolute Error (MAE)**
- **Mean Squared Error (MSE)**
- **R² Score**

These metrics help determine how accurately the model predicts house prices.

📈 Output

The project generates:
- Predicted house prices
- Model evaluation metrics
- Scatter plot comparing Actual vs Predicted prices

📚 Learning Outcomes

Through this project, I learned:
- Data preprocessing using Pandas.
- Feature selection for machine learning.
- Building and training a Linear Regression model.
- Model evaluation techniques.
- Data visualization using Matplotlib.

🚀 Future Improvements

- Add more features to improve prediction accuracy.
- Perform feature engineering.
- Use advanced regression models such as:
  - Random Forest Regressor
  - XGBoost
  - Gradient Boosting
- Deploy the model using Flask or Streamlit.
