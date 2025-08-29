#week 3
#question 1
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price
    
    #question 2
    def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# --- Prompt user input ---
price = float(input("Enter the original price of the item: "))
discount_percent = float(input("Enter the discount percentage: "))

# --- Call the function ---
final_price = calculate_discount(price, discount_percent)

print("Final price after discount:", final_price)

