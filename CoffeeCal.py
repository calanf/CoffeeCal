print("Coffee Spending Tracker")
coffee_price = float(input("Enter the price of one coffee: "))
cups = int(input("How many cups did you buy this week? "))
total = coffee_price * cups
print("You spent $", total, "on coffee this week.")
budget = float(input("Enter your weekly coffee budget: "))
difference = budget - total
print("Money left in budget:", difference)
if difference < 0:
    print("You went over your budget!")
else:
    print("You're within your budget!")
