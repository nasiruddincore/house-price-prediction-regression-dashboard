import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# -----------------------------
# 1. Create Synthetic Dataset
# -----------------------------
np.random.seed(42)

data = pd.DataFrame({
    "area": np.random.randint(500, 5000, 100),
    "bedrooms": np.random.randint(1, 5, 100),
    "bathrooms": np.random.randint(1, 4, 100),
    "age": np.random.randint(0, 20, 100),
})

data["price"] = (
    data["area"] * 3000 +
    data["bedrooms"] * 50000 +
    data["bathrooms"] * 30000 -
    data["age"] * 10000 +
    np.random.randint(-50000, 50000, 100)
)

# -----------------------------
# 2. Features & Target
# -----------------------------
X = data.drop("price", axis=1)
y = data["price"]

# -----------------------------
# 3. Train-Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# -----------------------------
# 4. Models
# -----------------------------
lr = LinearRegression()
rf = RandomForestRegressor()

lr.fit(X_train, y_train)
rf.fit(X_train, y_train)

# -----------------------------
# 5. Predictions
# -----------------------------
lr_pred = lr.predict(X_test)
rf_pred = rf.predict(X_test)

# -----------------------------
# 6. Evaluation
# -----------------------------
def evaluate(y_true, y_pred):
    print("MAE:", mean_absolute_error(y_true, y_pred))
    print("RMSE:", np.sqrt(mean_squared_error(y_true, y_pred)))
    print("R2:", r2_score(y_true, y_pred))

print("Linear Regression:")
evaluate(y_test, lr_pred)

print("\nRandom Forest:")
evaluate(y_test, rf_pred)

# -----------------------------
# 7. Visualization
# -----------------------------
plt.scatter(y_test, rf_pred)
plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("Actual vs Predicted")
plt.savefig("outputs/actual_vs_predicted.png")
plt.show()

# -----------------------------
# 8. Sample Prediction
# -----------------------------
sample = [[2000, 3, 2, 5]]
prediction = rf.predict(sample)
print("Predicted Price:", prediction[0])