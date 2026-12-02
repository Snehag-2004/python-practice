
def calculate_interest(metal, purity, amount, tenure):

    rates = {
        "gold": {18: 12, 22: 10, 24: 8},
        "silver": {925: 9, 950: 8, 999: 7},
        "platinum": {900: 10, 950: 9, 999: 8}
    }

    metal = metal.lower()

    if metal not in rates:
        raise ValueError("Invalid metal type")

    if purity not in rates[metal]:
        raise ValueError("Invalid purity")

    if amount <= 0 or tenure <= 0:
        raise ValueError("Amount and tenure must be positive")

    rate = rates[metal][purity]

    interest = amount * rate * tenure / 100

    return interest


try:
    metal = input("Enter metal: ")
    purity = int(input("Enter purity: "))
    amount = float(input("Enter loan amount: "))
    tenure = int(input("Enter tenure: "))

    result = calculate_interest(metal, purity, amount, tenure)

except TypeError as e:
    print("Missing Argument:", e)

except ValueError as e:
    print("Error:", e)

else:
    print("Interest Amount:", result)
    print("Total Amount:", amount + result)

finally:
    print("Loan processing completed")
