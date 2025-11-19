# # # import numpy as np
# # # import pandas as pd
# # # import random
# # #
# # #
# # # def generate_chit_fund(total_amount=None, members=None):
# # #     # If no inputs are provided, generate random values
# # #     if total_amount is None:
# # #         total_amount = int(input("Enter Chit Amount: "))  # Random chit amount
# # #     if members is None:
# # #         members = int(input("Enter Number of Months/Members: "))  # Random number of members
# # #
# # #     # First and last winner amounts
# # #     first_winner_amount = total_amount * 0.90
# # #     last_winner_amount = total_amount * 1.10
# # #
# # #     # Middle months count
# # #     middle_months = members - 2
# # #
# # #     # Generate evenly distributed amounts for middle months
# # #     middle_winner_amounts = list(np.linspace(first_winner_amount, last_winner_amount, middle_months + 2)[1:-1])
# # #
# # #     # Create chit fund distribution
# # #     monthly_distribution = {}
# # #     amounts = [first_winner_amount] + middle_winner_amounts + [last_winner_amount]
# # #
# # #     # Initial contributions
# # #     member_contributions = {member: total_amount // members for member in range(1, members + 1)}
# # #
# # #     # Fill the monthly distribution with updated winner amounts
# # #     for month in range(1, members + 1):
# # #         winner = month  # Sequential winner
# # #         total_collection = sum(member_contributions.values())
# # #
# # #         # Store the new winner amount
# # #         monthly_distribution[month] = {
# # #             "Winner": winner,
# # #             "Total Collection": total_collection,
# # #             "Winner Receives": round(amounts[month - 1], 2)
# # #         }
# # #
# # #         # Update the winner's contribution from the next month
# # #         if month < members:
# # #             member_contributions[winner] = total_amount // members * 1.2  # 20% increase after winning
# # #
# # #     # Convert to DataFrame and return
# # #     df_chit = pd.DataFrame.from_dict(monthly_distribution, orient='index')
# # #     return df_chit
# # #
# # #
# # # # Example usage
# # # df_new_chit = generate_chit_fund()
# # # print(df_new_chit)
# # import numpy as np
# # import pandas as pd
# # import random
# #
# #
# # def generate_chit_fund(total_amount=None, members=None):
# #     # If no inputs are provided, generate random values
# #     if total_amount is None:
# #         total_amount =  int(input("Enter Chit Amount: "))  # Random chit amount
# #     if members is None:
# #         members = int(input("Enter Chit Amount: "))  # Random number of members
# #
# #     # First and last winner amounts
# #     first_winner_amount = total_amount * 0.90
# #     last_winner_amount = total_amount * 1.10
# #
# #     # Middle months count
# #     middle_months = members - 2
# #
# #     # Generate evenly distributed amounts for middle months
# #     middle_winner_amounts = list(np.linspace(first_winner_amount, last_winner_amount, middle_months + 2)[1:-1])
# #
# #     # Create chit fund distribution
# #     monthly_distribution = {}
# #     amounts = [first_winner_amount] + middle_winner_amounts + [last_winner_amount]
# #
# #     # Adjust total payments to decrease systematically from first to last month
# #     total_payments = {}
# #     decreasing_factors = np.linspace(1.12, 0.88, members)  # Gradual decrement pattern
# #
# #     for i in range(1, members + 1):
# #         total_payments[i] = amounts[i - 1] * decreasing_factors[i - 1]
# #
# #     member_payments = {member: [] for member in range(1, members + 1)}
# #     total_leftover = 0  # Track leftover money after distributing each month
# #
# #     # Fill the monthly distribution with updated winner amounts
# #     for month in range(1, members + 1):
# #         winner = month  # Sequential winner
# #         total_collection = sum(total_payments.values()) / members
# #         winner_amount = round(amounts[month - 1], 2)
# #         leftover = total_collection - winner_amount
# #         total_leftover += leftover
# #
# #         # Store the new winner amount
# #         monthly_distribution[month] = {
# #             "Winner": winner,
# #             "Total Collection": total_collection,
# #             "Winner Receives": winner_amount,
# #             "Leftover": leftover
# #         }
# #
# #         # Store how much each person pays this month
# #         for member in range(1, members + 1):
# #             member_payments[member].append(total_payments[member] / members)
# #
# #         # Update the winner's contribution from the next month (increase by 500)
# #         if month < members:
# #             total_payments[winner] += 500  # Increase payment by 500 after winning
# #
# #     # Calculate A's total profit (sum of all leftover amounts)
# #     host_profit = total_leftover
# #
# #     # Convert to DataFrame
# #     df_chit = pd.DataFrame.from_dict(monthly_distribution, orient='index')
# #     df_payments = pd.DataFrame.from_dict(member_payments, orient='index',
# #                                          columns=[f"Month {i + 1}" for i in range(members)])
# #     df_total_payments = pd.DataFrame.from_dict(total_payments, orient='index', columns=["Total Paid"])
# #
# #     return df_chit, df_payments, df_total_payments, host_profit
# #
# #
# # # Example usage
# # df_new_chit, df_member_payments, df_total_payments, host_profit = generate_chit_fund()
# # print(df_new_chit)
# # print("-"*100)
# # print(df_total_payments)
# # print("-"*100)
# # print(df_member_payments)
# # print(f"Host's Profit: {host_profit}")
# # import numpy as np
# # import pandas as pd
# # import random
# #
# #
# # def generate_chit_fund(total_amount=None, members=None):
# #     # If no inputs are provided, generate random values
# #     if total_amount is None:
# #         total_amount = random.randint(30000, 100000)  # Random chit amount
# #     if members is None:
# #         members = random.randint(11, 12)  # Random number of members
# #
# #     # First and last winner amounts
# #     first_winner_amount = total_amount * 0.88  # Slightly reduced for higher profit
# #     last_winner_amount = total_amount * 1.12  # Adjusted to 8% increase for balancing payments
# #
# #     # Middle months count
# #     middle_months = members - 2
# #
# #     # Generate evenly distributed amounts for middle months
# #     middle_winner_amounts = list(np.linspace(first_winner_amount, last_winner_amount, middle_months + 2)[1:-1])
# #
# #     # Create chit fund distribution
# #     monthly_distribution = {}
# #     amounts = [first_winner_amount] + middle_winner_amounts + [last_winner_amount]
# #
# #     # Adjust total payments so that it decreases systematically
# #     total_payments = {}
# #     for i in range(1, members + 1):
# #         if i == 1:
# #             total_payments[i] = amounts[i - 1] * 1.18  # First member pays ~18% more
# #         elif i == members:
# #             total_payments[i] = amounts[i - 1] * 0.92  # Last member pays ~8% less
# #         else:
# #             decrement_factor = (1.18 - 0.92) / (members - 1)  # Gradual decrement
# #             total_payments[i] = amounts[i - 1] * (1.18 - decrement_factor * (i - 1))
# #
# #     member_payments = {member: [] for member in range(1, members + 1)}
# #     total_leftover = 0  # Track leftover money after distributing each month
# #
# #     # Fill the monthly distribution with updated winner amounts
# #     for month in range(1, members + 1):
# #         winner = month  # Sequential winner
# #         total_collection = sum(total_payments.values()) / members
# #         winner_amount = round(amounts[month - 1], 2)
# #         leftover = total_collection - winner_amount
# #         total_leftover += leftover
# #
# #         # Store the new winner amount
# #         monthly_distribution[month] = {
# #             "Winner": winner,
# #             "Total Collection": total_collection,
# #             "Winner Receives": winner_amount,
# #             "Leftover": leftover
# #         }
# #
# #         # Store how much each person pays this month
# #         for member in range(1, members + 1):
# #             member_payments[member].append(total_payments[member] / members)
# #
# #         # Update the winner's contribution from the next month (increase by 600 for more profit)
# #         if month < members:
# #             total_payments[winner] += 600  # Increase payment by 600 after winning
# #
# #     # Calculate A's total profit (sum of all leftover amounts)
# #     host_profit = total_leftover
# #
# #     # Convert to DataFrame
# #     df_chit = pd.DataFrame.from_dict(monthly_distribution, orient='index')
# #     df_payments = pd.DataFrame.from_dict(member_payments, orient='index',
# #                                          columns=[f"Month {i + 1}" for i in range(members)])
# #     df_total_payments = pd.DataFrame.from_dict(total_payments, orient='index', columns=["Total Paid"])
# #
# #     return df_chit, df_payments, df_total_payments, host_profit
# #
# #
# # # Example usage
# # df_new_chit, df_member_payments, df_total_payments, host_profit = generate_chit_fund()
# # print(df_new_chit)
# # # print(df_member_payments)
# # print(df_total_payments)
# # print(f"Host's Profit: {host_profit}")
# import numpy as np
# import pandas as pd
# import random
#
#
# def round_to_nearest_100(value):
#     return round(value / 100) * 100
#
#
# def generate_chit_fund(total_amount=None, members=None):
#     # If no inputs are provided, generate random values
#     if total_amount is None:
#         total_amount = int(input())  # Random chit amount
#     if members is None:
#         members = int(input())  # Random number of members
#
#     # First and last winner amounts
#     first_winner_amount = total_amount * 0.88  # Slightly reduced for higher profit
#     last_winner_amount = total_amount * 1.12  # Adjusted to 8% increase for balancing payments
#
#     # Middle months count
#     middle_months = members - 2
#
#     # Generate evenly distributed amounts for middle months
#     middle_winner_amounts = list(np.linspace(first_winner_amount, last_winner_amount, middle_months + 2)[1:-1])
#
#     # Create chit fund distribution
#     monthly_distribution = {}
#     amounts = [first_winner_amount] + middle_winner_amounts + [last_winner_amount]
#
#     # Adjust total payments so that it decreases systematically
#     total_payments = {}
#     for i in range(1, members + 1):
#         if i == 1:
#             total_payments[i] = round_to_nearest_100(amounts[i - 1] * 1.18)  # First member pays ~18% more
#         elif i == members:
#             total_payments[i] = round_to_nearest_100(amounts[i - 1] * 0.92)  # Last member pays ~8% less
#         else:
#             decrement_factor = (1.18 - 0.92) / (members - 1)  # Gradual decrement
#             total_payments[i] = round_to_nearest_100(amounts[i - 1] * (1.18 - decrement_factor * (i - 1)))
#
#     member_payments = {member: [] for member in range(1, members + 1)}
#     total_leftover = 0  # Track leftover money after distributing each month
#
#     # Fill the monthly distribution with updated winner amounts
#     for month in range(1, members + 1):
#         winner = month  # Sequential winner
#         total_collection = round_to_nearest_100(sum(total_payments.values()) / members)
#         winner_amount = round(amounts[month - 1], 2)
#         leftover = round_to_nearest_100(total_collection - winner_amount)
#         total_leftover += leftover
#
#         # Store the new winner amount
#         monthly_distribution[month] = {
#             "Winner": winner,
#             "Total Collection": total_collection,
#             "Winner Receives": winner_amount,
#             "Leftover": leftover
#         }
#
#         # Store how much each person pays this month
#         for member in range(1, members + 1):
#             member_payments[member].append(total_payments[member] / members)
#
#         # Update the winner's contribution from the next month (increase by 600 for more profit)
#         if month < members:
#             total_payments[winner] = round_to_nearest_100(
#                 total_payments[winner] + 600)  # Increase payment by 600 after winning
#
#     # Calculate A's total profit (sum of all leftover amounts)
#     host_profit = total_leftover
#
#     # Convert to DataFrame
#     df_chit = pd.DataFrame.from_dict(monthly_distribution, orient='index')
#     df_payments = pd.DataFrame.from_dict(member_payments, orient='index',
#                                          columns=[f"Month {i + 1}" for i in range(members)])
#     df_total_payments = pd.DataFrame.from_dict(total_payments, orient='index', columns=["Total Paid"])
#     df_total_payments = df_total_payments.applymap(round_to_nearest_100)
#
#     # Generate table for each person's monthly payments
#     df_member_monthly_payments = pd.DataFrame.from_dict(member_payments, orient='index',
#                                                         columns=[f"Month {i + 1}" for i in range(members)])
#     df_member_monthly_payments.insert(0, "Person", df_member_monthly_payments.index)
#
#     return df_chit, df_payments, df_total_payments, df_member_monthly_payments, host_profit
#
#
# # Example usage
# df_new_chit, df_member_payments, df_total_payments, df_member_monthly_payments, host_profit = generate_chit_fund()
# print(df_new_chit)
# # print(df_member_payments)
# print(df_total_payments)
# print(df_member_monthly_payments)
# print(f"Host's Profit: {host_profit}")
#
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
            "Winner Receives": winner_amount,
            "Total Paid": round_to_nearest_10(total_payments[winner]),
            "Total Collection": total_collection,

            "Leftover": leftover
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
print(df_member_monthly_payments)
print("-"*100)
print(f"Host's Profit: {host_profit}")
print("-"*100)

