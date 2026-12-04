
import time
import sys


# ==========================================
# 1. REUSABLE LOADING ANIMATION
# ==========================================

def loading(message, duration=1):

    frames = ["", ".", "..", "..."]
    start_time = time.time()

    try:
        while time.time() - start_time < duration:

            for frame in frames:
                sys.stdout.write(f"\r{message}{frame}   ")
                sys.stdout.flush()

                time.sleep(0.2)

                if time.time() - start_time >= duration:
                    break

        sys.stdout.write(f"\r{message}... Done!\n")
        sys.stdout.flush()

    except KeyboardInterrupt:
        print("\nOperation interrupted by user.")
        raise


# ==========================================
# 2. IMPORT LIBRARIES
# ==========================================

print("Loading libraries", end="", flush=True)

try:
    import numpy as np

    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import (
        mean_squared_error,
        mean_absolute_error,
        r2_score,
    )

    # Loading animation
    for _ in range(3):
        for dots in range(1, 4):
            sys.stdout.write(
                "\rLoading libraries" + "." * dots + "   "
            )
            sys.stdout.flush()
            time.sleep(0.3)

    print("\rAll the libraries are imported successfully! ")

except ImportError as e:
    print(f"\nLibrary import failed: {e}")
    print("Install using: pip install numpy scikit-learn")
    sys.exit(1)


# ==========================================
# 3. CREATE DATASET
# ==========================================

try:

    loading("Creating dataset", 1)

    # Features: House area in square feet
    X = np.array([
        [500],
        [700],
        [900],
        [1100],
        [1300],
        [1500],
        [1700],
        [1900],
        [2100],
        [2300]
    ])

    # Targets: House prices in lakh rupees
    y = np.array([
        20, 25, 30, 35, 40,
        45, 50, 55, 60, 65
    ])

    # Dataset validation
    if len(X) != len(y):
        raise ValueError(
            "Features and targets must have equal lengths."
        )

    if len(X) < 2:
        raise ValueError("Dataset must contain at least 2 samples.")

    if not np.isfinite(X).all() or not np.isfinite(y).all():
        raise ValueError("Dataset contains invalid values.")

    if X.ndim != 2 or y.ndim != 1:
        raise ValueError("Invalid dataset dimensions.")

    print("Dataset created successfully!\n")

except (ValueError, TypeError) as e:
    print(f"Dataset creation failed: {e}")
    sys.exit(1)


# ==========================================
# 4. TRAIN-TEST SPLIT
# ==========================================

try:

    loading("Splitting dataset into training and testing data", 1)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    print("--------------------------------")
    print("Training Data: ", X_train, y_train)
    print("--------------------------------")
    print("Testing Data: ", X_test, y_test)
    print("--------------------------------\n")

except ValueError as e:
    print(f"Data splitting failed: {e}")
    sys.exit(1)


# ==========================================
# 5. CREATE AND TRAIN MODEL
# ==========================================

try:

    loading("Initializing Linear Regression model", 1)

    model = LinearRegression()

    loading("Training Linear Regression model", 2)

    model.fit(X_train, y_train)

    print("Model is trained successfully!")

except Exception as e:
    print(f"Model training failed: {e}")
    sys.exit(1)


# ==========================================
# 6. MAKE PREDICTIONS
# ==========================================

try:

    loading("Predicting house prices", 1)

    y_pred = model.predict(X_test)

    print("--------------------------------")
    print("Actual Prices: ", y_test)
    print("Predicted Prices: ", y_pred)
    print("--------------------------------\n")

except Exception as e:
    print(f"Prediction failed: {e}")
    sys.exit(1)


# ==========================================
# 7. MODEL EVALUATION
# ==========================================

try:

    loading("Calculating model performance metrics", 1)

    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    rmse = np.sqrt(mse)

    print("\n========== MODEL EVALUATION ==========")

    print("Mean Absolute Error (MAE): ", mae)
    print("Mean Squared Error (MSE): ", mse)
    print("R2 Score: ", r2)
    print("RMSE: ", rmse)

    print("--------------------------------\n")

except Exception as e:
    print(f"Model evaluation failed: {e}")
    sys.exit(1)


# ==========================================
# 8. PREDICT NEW HOUSE PRICE
# ==========================================

try:

    loading("Preparing new house prediction", 1)

    new_hourse = np.array([[1400]])

    if new_hourse[0][0] <= 0:
        raise ValueError("House area must be greater than zero.")

    loading("Predicting price for 1400 square feet", 1)

    predicted_price = model.predict(new_hourse)

    print("--------------------------------")
    print(
        "Predicted Price for 1400 square feet: ",
        predicted_price
    )
    print("--------------------------------")

except ValueError as e:
    print(f"Invalid prediction input: {e}")

except Exception as e:
    print(f"New house prediction failed: {e}")


# ==========================================
# 9. PROGRAM COMPLETED
# ==========================================

print("\nMachine Learning pipeline executed successfully!")
