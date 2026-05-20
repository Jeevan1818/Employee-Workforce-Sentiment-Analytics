def generate_insights(positive_percent):

    insights = []

    if positive_percent > 60:
        insights.append(
            "Employee morale appears healthy across departments."
        )

    else:
        insights.append(
            "Workforce satisfaction requires improvement."
        )

    insights.append(
        "AI analytics indicates workload balance affects employee sentiment."
    )

    insights.append(
        "Positive work culture strongly improves workforce productivity."
    )

    return insights