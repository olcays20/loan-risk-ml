def calculate_risk_level(credit_score, debt_ratio, income):

    risk_score = 0

    if credit_score < 500:
        risk_score += 2

    if debt_ratio > 0.6:
        risk_score += 2

    if income < 4000:
        risk_score += 1

    if risk_score <= 1:
        return "Low Risk"
    elif risk_score == 2:
        return "Medium Risk"
    else:
        return "High Risk"