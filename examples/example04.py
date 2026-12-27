EXCHANGE_RATE = 4100
amount_usd = float(input("Enter amount in USD : "))
amount_riel = amount_usd * EXCHANGE_RATE

print(f"Total amount in riel: {amount_riel}")