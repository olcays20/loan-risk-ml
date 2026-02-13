from model import LoanRiskModel
from risk_logic import calculate_risk_level

model = LoanRiskModel("data.csv")

while True:
    print("\n===== LOAN RISK SYSTEM =====")
    print("1 - Train Model")
    print("2 - Predict Loan Approval")
    print("3 - Exit")

    choice = input("Select: ")

    if choice == "1":
        model.train()

    elif choice == "2":

        age = int(input("Age: "))
        income = float(input("Monthly Income: "))
        credit_score = int(input("Credit Score: "))
        loan_amount = float(input("Loan Amount: "))
        debt_ratio = float(input("Debt Ratio (0-1): "))
        employment_years = int(input("Employment Years: "))

        features = [
            age,
            income,
            credit_score,
            loan_amount,
            debt_ratio,
            employment_years
        ]

        result = model.predict(features)

        if result:
            prediction, probability = result

            risk = calculate_risk_level(credit_score, debt_ratio, income)

            print("\n----- RESULT -----")

            if prediction == 1:
                print("Decision: LOAN REJECTED")
            else:
                print("Decision: LOAN APPROVED")

            print(f"Default Probability: {probability:.2f}")
            print(f"Risk Level: {risk}")

    elif choice == "3":
        break

    else:
        print("Invalid choice.")