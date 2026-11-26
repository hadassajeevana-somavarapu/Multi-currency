# Multi-Currency Travel Budget Analysis
# Converts expenses from foreign currencies to a base currency, applies conversion fees,
# compares total spending against a planned budget, and finds the highest expense category.


def analyze_travel_budget(base_currency, budget_limit, exchange_rates, fee_percent, expenses):
    """
    exchange_rates: dict mapping currency code -> units of base_currency per 1 unit of foreign currency
                    (e.g., {'USD': 84.0, 'EUR': 91.5, 'INR': 1.0})
    fee_percent: float percentage fee applied to converted amounts (e.g., 2.5 for 2.5%)
    expenses: list of dicts with keys 'category', 'amount', and 'currency'
    """
    category_totals = {}
    detailed_items = []

    for item in expenses:
        category = item["category"].strip().title()
        amount = float(item["amount"])
        currency = item["currency"].strip().upper()

        if currency not in exchange_rates:
            print(f"Warning: Exchange rate for '{currency}' not found. Skipping '{category}'.")
            continue

        rate = exchange_rates[currency]
        converted_amount = amount * rate
        fee_amount = converted_amount * (fee_percent / 100.0)
        total_item_cost = converted_amount + fee_amount

        category_totals[category] = category_totals.get(category, 0.0) + total_item_cost
        detailed_items.append({
            "category": category,
            "original": f"{amount:.2f} {currency}",
            "converted": converted_amount,
            "fee": fee_amount,
            "total": total_item_cost,
        })

    total_spent = sum(category_totals.values())
    difference = budget_limit - total_spent

    if category_totals:
        largest_category = max(category_totals, key=category_totals.get)
        largest_amount = category_totals[largest_category]
    else:
        largest_category = None
        largest_amount = 0.0

    return {
        "detailed_items": detailed_items,
        "category_totals": category_totals,
        "total_spent": total_spent,
        "budget_limit": budget_limit,
        "difference": difference,
        "largest_category": largest_category,
        "largest_amount": largest_amount,
    }


def print_report(result, base_currency, fee_percent):
    print("\n" + "=" * 65)
    print("MULTI-CURRENCY TRAVEL BUDGET ANALYSIS REPORT")
    print("=" * 65)

    print("\n--- Expense Breakdown ---")
    for entry in result["detailed_items"]:
        print(
            f"{entry['category']:<15} | Orig: {entry['original']:<12} | "
            f"Conv: {entry['converted']:>9.2f} | Fee ({fee_percent}%): {entry['fee']:>7.2f} | "
            f"Total: {entry['total']:>9.2f} {base_currency}"
        )

    print("\n--- Spending by Category ---")
    for cat, total in result["category_totals"].items():
        print(f"  * {cat:<15}: {total:>10.2f} {base_currency}")

    print("\n--- Budget Comparison ---")
    print(f"  Planned Budget : {result['budget_limit']:>10.2f} {base_currency}")
    print(f"  Total Spent    : {result['total_spent']:>10.2f} {base_currency}")

    if result["difference"] >= 0:
        print(f"  Status         : Within Budget ({result['difference']:.2f} {base_currency} remaining)")
    else:
        print(f"  Status         : Over Budget ({abs(result['difference']):.2f} {base_currency} exceeded)")

    print("\n--- Largest Expense Category ---")
    if result["largest_category"]:
        share = (result["largest_amount"] / result["total_spent"] * 100) if result["total_spent"] > 0 else 0
        print(
            f"  Highest Category: {result['largest_category']} "
            f"({result['largest_amount']:.2f} {base_currency}, {share:.1f}% of total spend)"
        )
    else:
        print("  No valid expenses recorded.")
    print("=" * 65)


def main():
    base_currency = input("Enter base currency (e.g., INR, USD): ").strip().upper() or "INR"
    budget_limit = float(input(f"Enter planned total budget ({base_currency}): "))
    fee_percent = float(input("Enter currency conversion fee percentage (e.g., 2.5): "))

    num_rates = int(input("How many exchange rates do you want to enter? "))
    exchange_rates = {base_currency: 1.0}
    for _ in range(num_rates):
        curr = input("  Foreign currency code (e.g., USD, EUR): ").strip().upper()
        rate = float(input(f"  1 {curr} in {base_currency}: "))
        exchange_rates[curr] = rate

    num_expenses = int(input("\nHow many travel expenses do you want to enter? "))
    expenses = []
    for i in range(1, num_expenses + 1):
        print(f"\nExpense #{i}:")
        category = input("  Category (e.g., Flights, Accommodation, Food, Transport): ").strip()
        amount = float(input("  Amount: "))
        currency = input("  Currency code: ").strip().upper()
        expenses.append({"category": category, "amount": amount, "currency": currency})

    result = analyze_travel_budget(
        base_currency=base_currency,
        budget_limit=budget_limit,
        exchange_rates=exchange_rates,
        fee_percent=fee_percent,
        expenses=expenses,
    )
    print_report(result, base_currency, fee_percent)


if __name__ == "__main__":
    main()
