
import os
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)

# --------------------------------------------------
# 1. LOAD DATASET
# --------------------------------------------------

df = pd.read_csv("../data/merged_dataset.csv")

features = [
    "age",
    "weight",
    "height",
    "sugar_level",
    "diabetes",
    "hypertension",
    "sugar",
    "sodium",
    "sugar_per_kg",
    "sodium_per_kg",
    "preservative_count"
]

target = "health_score"

# Check required columns
required_columns = features + [target]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing columns: {missing_columns}")

# Convert columns to numeric
df[required_columns] = df[required_columns].apply(
    pd.to_numeric, errors="coerce"
)

# Remove rows without target values
df = df.dropna(subset=[target])

X = df[features]
y = df[target]

print("Dataset shape:", df.shape)
print("Features:", len(features))
print("Missing feature values:", X.isna().sum().sum())

# --------------------------------------------------
# 2. TRAIN TEST SPLIT
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# --------------------------------------------------
# 3. CREATE PIPELINE
# --------------------------------------------------

pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("model", RandomForestRegressor(random_state=42))
])

# --------------------------------------------------
# 4. HYPERPARAMETER TUNING
# --------------------------------------------------

param_grid = {
    "model__n_estimators": [200, 300, 500],
    "model__max_depth": [None, 10, 20, 30],
    "model__min_samples_split": [2, 5, 10],
    "model__min_samples_leaf": [1, 2, 4],
    "model__max_features": [1.0, "sqrt", 0.7],
    "model__bootstrap": [True, False]
}

grid_search = RandomizedSearchCV(
    estimator=pipeline,
    param_distributions=param_grid,
    n_iter=40,
    cv=5,
    scoring="r2",
    n_jobs=-1,
    verbose=2,
    random_state=42
)

# --------------------------------------------------
# 5. TRAIN MODEL
# --------------------------------------------------

print("\nStarting model training...")

grid_search.fit(X_train, y_train)

best_model = grid_search.best_estimator_

print("\nModel training completed!")

print("Best Parameters:")
print(grid_search.best_params_)

print(
    "Best Cross-validation R2:",
    round(grid_search.best_score_, 4)
)

# --------------------------------------------------
# 6. MODEL EVALUATION
# --------------------------------------------------

y_pred = best_model.predict(X_test)

r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)

print("\n--------- MODEL EVALUATION ---------")

print(f"R2 Score: {r2:.4f}")
print(f"MAE: {mae:.4f}")
print(f"MSE: {mse:.4f}")
print(f"RMSE: {rmse:.4f}")

# --------------------------------------------------
# 7. FEATURE IMPORTANCE
# --------------------------------------------------

rf_model = best_model.named_steps["model"]

importance = pd.DataFrame({
    "Feature": features,
    "Importance": rf_model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\n--------- FEATURE IMPORTANCE ---------")
print(importance.to_string(index=False))

# --------------------------------------------------
# 8. SAVE MODEL
# --------------------------------------------------

os.makedirs("../model", exist_ok=True)

model_path = "../model/health_score_model.pkl"
feature_path = "../model/feature_names.pkl"

joblib.dump(best_model, model_path)
joblib.dump(features, feature_path)

print("\nModel saved successfully!")
print("Model:", model_path)
print("Features:", feature_path)
