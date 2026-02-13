import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix

class LoanRiskModel:

    def __init__(self, data_path):
        self.data_path = data_path
        self.model = Pipeline([
            ("scaler", StandardScaler()),
            ("logreg", LogisticRegression(max_iter=1000))
        ])
        self.trained = False

    def train(self):
        df = pd.read_csv(self.data_path)

        X = df.drop("default", axis=1)
        y = df["default"]

        X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
        )

        self.model.fit(X_train, y_train)
        self.trained = True

        predictions = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, predictions)

        print("Model trained successfully.")
        print(f"Accuracy: {accuracy:.2f}")

        print("\nConfusion Matrix:")
        print(confusion_matrix(y_test, predictions))

        print("\nClassification Report:")
        print(classification_report(y_test, predictions))

    def predict(self, features):
        if not self.trained:
            print("Model not trained yet.")
            return None

        prediction = self.model.predict([features])
        probability = self.model.predict_proba([features])[0][1]

        return prediction[0], probability