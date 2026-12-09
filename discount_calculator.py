# TODO 1: Define a function that accepts the original price and discount percentage as parameters.

# TODO 2: Inside the function, check if the price or discount values are invalid.

# TODO 3: If the values are invalid, return a signal indicating invalid input.

# TODO 4: Otherwise, compute the savings and final price, and return both values.

# TODO 5: Outside the function, ask the user for the original price and discount percentage.

# TODO 6: Call your function using the user's inputs and store the returned result.

# TODO 7: Check the returned result and display either an error message or the formatted final price and savings.

def apply_discount(original_price, discount_percentage):
    if isinstance(original_price, str) or isinstance(discount_percentage, str) or original_price <= 0 or discount_percentage <0 or discount_percentage > 100:
        return "invalid input, please try again"
    else:
        savings = (discount_percentage / 100) * original_price
        final_price = original_price - savings
        return f"Your new total is ${final_price:.2f}, you saved ${savings:.2f}"

original_price = float(input("Please enter the original price\n"))

discount_percentage = float(input("Please enter the discount rate\n"))

print(apply_discount(original_price=original_price, discount_percentage=discount_percentage))