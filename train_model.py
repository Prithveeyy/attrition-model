import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv(r"C:\Users\Prithvee\Downloads\dataset.csv")

df = df.drop("EmployeeID", axis=1)

X = df.drop("Attrition", axis=1)

y = df["Attrition"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    min_samples_split=10,
    min_samples_leaf=5,
    random_state=42
)

model.fit(X_train, y_train)

pickle.dump(model, open("attrition_model.pkl", "wb"))

print("MODEL SAVED SUCCESSFULLY")
