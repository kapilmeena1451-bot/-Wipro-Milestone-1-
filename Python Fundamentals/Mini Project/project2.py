# Project 2: Server Cost Calculator

# Given values
cost_per_hour = 0.51
hours_per_day = 24
days_per_week = 7
days_per_month = 30
budget = 918

# Calculations
cost_per_day = cost_per_hour * hours_per_day
cost_per_week = cost_per_day * days_per_week
cost_per_month = cost_per_day * days_per_month
days_server_can_run = budget / cost_per_day

# Display results
print("Server Cost Calculator")
print("----------------------")
print(f"Cost to operate one server per day: ${cost_per_day:.2f}")
print(f"Cost to operate one server per week: ${cost_per_week:.2f}")
print(f"Cost to operate one server per month: ${cost_per_month:.2f}")
print(f"Number of days the server can run with ${budget}: {days_server_can_run:.2f} days")