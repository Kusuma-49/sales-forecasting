from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
import joblib
import os

def train_model(df):

    X = df[
        [
            "Units_Sold",
            "Inventory",
            "Lead_Time",
            "Order_Cost",
            "Holding_Cost"
        ]
    ]

    y = df["Revenue"]

    X_train,X_test,y_train,y_test = train_test_split(
        X,y,test_size=0.2,random_state=42
    )

    model = RandomForestRegressor()

    model.fit(X_train,y_train)

    score = r2_score(
        y_test,
        model.predict(X_test)
    )

    os.makedirs("models",exist_ok=True)

    joblib.dump(
        model,
        "models/sales_model.pkl"
    )

    return score