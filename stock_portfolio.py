stocks = {}

n = int(input("Enter number of stocks: "))

for i in range(n):
    name = input("Enter stock name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter stock price: "))

    stocks[name] = quantity * price

total = sum(stocks.values())

print("\nStock Portfolio")

for name, value in stocks.items():
    print(name, ":", value)

print("Total Investment:", total)