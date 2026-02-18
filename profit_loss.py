actual_cost = float(input("Please enter the actual product price:"))
sell_cost = float(input("Please enter the selling cost of the product:"))

if(sell_cost > actual_cost):
    amount = sell_cost - actual_cost
    print("Total Profit = {0}".format(amount))
else:
    print("Sorry, no profit.")