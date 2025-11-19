import numpy as np
import pandas as pd
import random


def round_to_nearest_10(value):
    return round(value / 10) * 10


def generate_chit_fund(total_amount=None, members=None):
    # If no inputs are provided, generate random values
    if total_amount is None:
        total_amount = int(input("Enter the total chit amount: "))
    if members is None:
        members = int(input("Enter the number of members: "))

    # First and last winner amounts
    first_winner_amount = total_amount * 0.88  # Slightly reduced for higher profit
    last_winner_amount = total_amount * 1.12  # Adjusted to 8% increase for balancing payments

    # Middle months count
    middle_months = members - 2

    # Generate evenly distributed amounts for middle months
    middle_winner_amounts = list(np.linspace(first_winner_amount, last_winner_amount, middle_months + 2)[1:-1])

    # Create chit fund distribution
    monthly_distribution = {}
    amounts = [first_winner_amount] + middle_winner_amounts + [last_winner_amount]

    # Adjust total payments so that it decreases systematically
    total_payments = {}
    decrement_step = (1.18 - 0.92) / (members - 1)  # Gradual decrement for systematic decrease
    for i in range(1, members + 1):
        factor = 1.18 - (decrement_step * (i - 1))
        total_payments[i] = round_to_nearest_10(amounts[i - 1] * factor)

    # Ensure Total Paid is strictly decreasing in order
    total_paid_values = sorted(total_payments.values(), reverse=True)
    for i, key in enumerate(total_payments.keys()):
        total_payments[key] = total_paid_values[i]

    member_payments = {member: [] for member in range(1, members + 1)}
    total_leftover = 0  # Track leftover money after distributing each month

    # Fill the monthly distribution with updated winner amounts
    for month in range(1, members + 1):
        winner = month  # Sequential winner
        total_collection = round_to_nearest_10(sum(total_payments.values()) / members)
        winner_amount = round_to_nearest_10(amounts[month - 1])
        leftover = round_to_nearest_10(total_collection - winner_amount)
        total_leftover += leftover

        # Store the new winner amount
        monthly_distribution[month] = {
            "Amount Received": winner_amount,
            "Total Paid": round_to_nearest_10(total_payments[winner]),
            # "Total Collection": total_collection,
            # "Leftover": leftover
        }

        # Store how much each person pays this month
        for member in range(1, members + 1):
            member_payments[member].append(round_to_nearest_10(total_payments[member] / members))

        # Update the winner's contribution from the next month (increase by 600 for more profit)
        if month < members:
            total_payments[winner] = round_to_nearest_10(
                total_payments[winner] + 600)  # Increase payment by 600 after winning

    # Calculate A's total profit (sum of all leftover amounts)
    host_profit = total_leftover

    # Convert to DataFrame
    df_chit = pd.DataFrame.from_dict(monthly_distribution, orient='index')
    df_payments = pd.DataFrame.from_dict(member_payments, orient='index',
                                         columns=[f"Month {i + 1}" for i in range(members)])

    # Generate table for each person's monthly payments
    pd.set_option('display.max_columns', None)  # Show all columns
    pd.set_option('display.width', 1000)  # Expand width for better visibility
    df_member_monthly_payments = pd.DataFrame.from_dict(member_payments, orient='index',
                                                        columns=[f"Month {i + 1}" for i in range(members)])
    df_member_monthly_payments.insert(0, "Person", df_member_monthly_payments.index)

    return df_chit, df_payments, df_member_monthly_payments, host_profit


# Example usage
df_new_chit, df_member_payments, df_member_monthly_payments, host_profit = generate_chit_fund()
print("-"*100)

print(df_new_chit)
print("-"*100)

# print(df_member_payments)
# print(df_member_monthly_payments.to_dict())
print(df_member_monthly_payments)

print("-"*100)
print(f"Host's Profit: {host_profit}")
print("-"*100)