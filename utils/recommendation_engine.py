def generate_recommendations(df):

    recommendations = []

    category_profit = (
        df.groupby("Category")["Profit"]
        .sum()
        .sort_values(ascending=False)
    )

    best_category = category_profit.idxmax()

    recommendations.append(
        f"Increase focus and inventory for {best_category} products "
        f"because it generates the highest total profit."
    )

    worst_category = category_profit.idxmin()

    recommendations.append(
        f"Review pricing, costs and discounts for {worst_category} "
        f"because it has the lowest total profit."
    )

    region_profit = (
        df.groupby("Region")["Profit"]
        .sum()
        .sort_values(ascending=False)
    )

    best_region = region_profit.idxmax()

    recommendations.append(
        f"Focus marketing and sales activities in {best_region} region "
        f"because it generates the highest profit."
    )

    worst_region = region_profit.idxmin()

    recommendations.append(
        f"Investigate the {worst_region} region because it has "
        f"the lowest regional profit."
    )

    average_discount = df["Discount"].mean()

    if average_discount > 0.15:
        recommendations.append(
            f"Average discount is {average_discount * 100:.2f}%. "
            "Consider reducing unnecessary discounts to improve profit."
        )
    else:
        recommendations.append(
            f"Average discount is {average_discount * 100:.2f}%, "
            "which is within a reasonable range."
        )

    return recommendations