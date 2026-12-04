# 1 - Collect bug information
project = input("Enter the name of the project: ")
bug_number = input("Enter the bug identification number: ")
description = input("Provide a brief description of the bug: ")

# 2 - Determine the severity level
severity = int(input("Enter the severity level (1-5): "))

# 3 - Estimated time required for bug resolution
fix_hours = float(input("Enter the estimated hours required to resolve the bug: "))

# 4 - Developer's hourly charge
developer_rate = float(input("Enter the developer's hourly rate: "))

# 5 - Check whether the bug can be reproduced
is_reproducible = input("Can the bug be reproduced? (yes/no): ").lower()

# 6 - Calculate the estimated bug resolution cost
fix_cost = fix_hours * developer_rate

# 7 - Estimate testing duration (25% of fixing time)
testing_hours = fix_hours * 0.25

# 8 - Calculate combined development time and expenses
combined_hours = fix_hours + testing_hours
testing_cost = testing_hours * developer_rate
overall_cost = fix_cost + testing_cost

# 9 - Evaluate the bug using comparison and logical operators
critical_bug = severity >= 4
extended_time = fix_hours > 8
over_budget = overall_cost > 1000
needs_immediate_attention = critical_bug and is_reproducible == "yes"

# 10 - Generate and display the formatted bug report
print("\n=== Bug Summary Report ===")

print(f"Project Name: {project}")
print(f"Bug Reference ID: {bug_number}")
print(f"Bug Description: {description}")
print(f"Severity Level: {severity}")
print(f"Estimated Resolution Time: {fix_hours:.2f} hours")
print(f"Developer's Hourly Rate: ${developer_rate:.2f}")
print(f"Bug Reproducibility: {is_reproducible.capitalize()}")

print("\n--- Estimated Cost Breakdown ---")
print(f"Bug Resolution Cost: ${fix_cost:.2f}")
print(f"Testing Duration (25%): {testing_hours:.2f} hours")
print(f"Testing Expenses: ${testing_cost:.2f}")
print(f"Combined Development Time: {combined_hours:.2f} hours")
print(f"Overall Estimated Cost: ${overall_cost:.2f}")

print("\n--- Bug Evaluation ---")
print(f"Critical Bug: {critical_bug}")
print(f"Additional Time Required: {extended_time}")
print(f"Budget Limit Exceeded: {over_budget}")
print(f"Immediate Attention Required: {needs_immediate_attention}")

print("\n=== End of Bug Summary Report ===")