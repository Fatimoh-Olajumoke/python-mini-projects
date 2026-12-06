name = input("Enter your name: ")

food_item1 = input("Enter food item 1: ")
food_item2 = input("Enter food item 2: ")
food_item3 = input("Enter food item 3: ")

price1 = float(input("Enter price 1: "))
price2 = float(input("Enter price 2: "))
price3 = float(input("Enter price 3: "))

quantity1 = int(input("Enter quantity 1: "))
quantity2 = int(input("Enter quantity 2: "))
quantity3 = int(input("Enter quantity 3: "))

total1 = price1 * quantity1
total2 = price2 * quantity2
total3 = price3 * quantity3

subtotal = total1 + total2 + total3

if subtotal >= 10000:
    discount = 5
else:
    discount = 0

discount_amount = subtotal * discount / 100
final_total = subtotal - discount_amount

amount_paid = float(input("Enter amount paid: "))

if amount_paid < final_total:
    print("Insufficient payment!")
    print("Outstanding amount: ₦", final_total - amount_paid)

else:
    balance = amount_paid - final_total

    print("\n========== RESTAURANT RECEIPT ==========")
    print("Customer:", name)
    print(food_item1, "x", quantity1, "=", total1)
    print(food_item2, "x", quantity2, "=", total2)
    print(food_item3, "x", quantity3, "=", total3)
    print("----------------------------------------")
    print("Subtotal: ₦", subtotal)
    print("Discount:", discount, "%")
    print("Discount amount: ₦", discount_amount)
    print("Final total: ₦", final_total)
    print("Amount paid: ₦", amount_paid)
    print("Change: ₦", balance)
    print("Payment approved!")

    if final_total < 5000:
        print("Order classification: Small")
    elif final_total < 10000:
        print("Order classification: Medium")
    else:
        print("Order classification: Large")