
# Import the math module
import math

# Financial data for a small business
daily_sales = [15000, 22000, 18000, 25000, 20000]
daily_expenses = [5000, 7000, 6000, 8000, 5000]

# Calculate total revenue and expenses using sum()
total_revenue = sum(daily_sales)
total_expenses = sum(daily_expenses)

# Find the highest daily sale using max()
highest_sale = max(daily_sales)

# Calculate profit
total_profit = total_revenue - total_expenses

# Calculate average daily revenue
average_sales = total_revenue / len(daily_sales)

# Use a math function to calculate the square root
sales_variation = math.sqrt(average_sales)

# Display the financial report
print("===== SMALL BUSINESS FINANCIAL REPORT =====")
print(f"Total Revenue: ₦{total_revenue:,.2f}")
print(f"Total Expenses: ₦{total_expenses:,.2f}")
print(f"Total Profit: ₦{total_profit:,.2f}")
print(f"Average Daily Sales: ₦{average_sales:,.2f}")
print(f"Highest Daily Sale: ₦{highest_sale:,.2f}")
print(f"Square Root of Average Sales: {sales_variation:,.2f}")
print("============================================")

