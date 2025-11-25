name = 'DKU'
stock_price = 100
stock_code = '12345'
stock_price_daily_growth_factor = 1.2
growth_days = 10
print(f"the company is {name}, the code is {stock_code},the current stock price is {stock_price}.")
print("Since the stock daily growth factor is %.2f, after %d days' growth, the final price will be %4.2f" % (stock_price_daily_growth_factor,growth_days,stock_price*(stock_price_daily_growth_factor**growth_days)))
