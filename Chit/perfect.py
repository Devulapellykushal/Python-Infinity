# def register_members():
#     members = []
#     num_members = int(input("Enter number of members (equal to number of months): "))
#     for i in range(num_members):
#         name = input(f"Enter name of member {i + 1}: ")
#         members.append(name)
#     return members, num_members
#
#
# def generate_chit_fund_details(members, months, payout_amount):
#     winners = []
#     remaining_members = members.copy()  # Use members in a fixed order
#     decrement_step = (payout_amount // 10) // (months - 1)  # Ensure smooth decrement
#     monthly_contributions = [payout_amount // 10 - (i * decrement_step) for i in range(months)]  # More controlled decreasing contribution
#     contributions = {member: payout_amount // 10 for member in members}  # Initial contributions
#     total_contributions = {member: 0 for member in members}  # Track overall payments
#     details = {}
#
#     for month in range(1, months + 1):
#         if not remaining_members:
#             remaining_members = members.copy()  # Restart order if exhausted
#
#         winner = remaining_members.pop(0)  # Assign winner in fixed order
#         winners.append((month, winner, payout_amount))
#
#         details[month] = {"winner": winner, "payout": payout_amount, "contributions": {}}
#
#         for member in members:
#             if member == winner:
#                 contributions[member] = monthly_contributions[month - 1]  # Winner pays the respective month's amount
#             elif member in [win[1] for win in winners]:  # If already won before
#                 contributions[member] = payout_amount // 10  # Fixed contribution after winning
#             else:
#                 contributions[member] = monthly_contributions[month - 1]
#
#             details[month]["contributions"][member] = contributions[member]
#             total_contributions[member] += contributions[member]  # Accumulate total contribution
#
#     return details, total_contributions
#
#
# if __name__ == "__main__":
#     members_list, months_duration = register_members()
#     payout_amount = int(input("Enter the fixed payout amount: "))
#     chit_details, total_contributions = generate_chit_fund_details(members=members_list, months=months_duration, payout_amount=payout_amount)
#
#     while True:
#         try:
#             selected_month = int(input("Enter the month number to view details (1-{}), or 0 to exit: ".format(months_duration)))
#             if selected_month == 0:
#                 break
#             elif 1 <= selected_month <= months_duration:
#                 print("-" * 50)
#                 print(
#                     f"Month {selected_month}: Winner is {chit_details[selected_month]['winner']}, Receives: {chit_details[selected_month]['payout']}")
#                 print("-" * 50)
#
#                 for member in sorted(chit_details[selected_month]["contributions"], key=lambda x: members_list.index(x)):
#                     print(f"{member} contributes: {chit_details[selected_month]['contributions'][member]}")
#                 print("-" * 50)
#                 print("Total Contributions of Members:")
#                 for member in members_list:
#                     print(f"{member} --------> {total_contributions[member]}")
#             else:
#                 print(f"Invalid month. Please enter a number between 1 and {months_duration}.")
#         except ValueError:
#             print("Invalid input! Please enter a valid number.")
# 2.
# def register_members():
#     members = []
#     num_members = int(input("Enter number of members (equal to number of months): "))
#     for i in range(num_members):
#         name = input(f"Enter name of member {i + 1}: ")
#         members.append(name)
#     return members, num_members
#
#
# def generate_chit_fund_details(members, months, payout_amount):
#     winners = []
#     remaining_members = members.copy()  # Use members in a fixed order
#
#     base_contribution = payout_amount // 10  # 10% of payout amount
#     last_month_contribution = base_contribution // 2  # Last month is 50% of first month
#     total_decrement = base_contribution - last_month_contribution
#
#     # Calculate decrement step for smooth decrease
#     decrement_step = (total_decrement // (months - 1)) // 100 * 100
#
#     if decrement_step == 0:
#         decrement_step = 100  # Ensure decrement is at least 100
#
#     # Create monthly contributions list
#     monthly_contributions = [base_contribution - (i * decrement_step) for i in range(months)]
#     monthly_contributions[-1] = last_month_contribution  # Set last month value
#
#     # Ensure all values are multiples of 100
#     monthly_contributions = [max(contribution, last_month_contribution) for contribution in monthly_contributions]
#
#     contributions = {member: base_contribution for member in members}  # Initial contributions
#     total_contributions = {member: 0 for member in members}  # Track overall payments
#     details = {}
#
#     for month in range(1, months + 1):
#         if not remaining_members:
#             remaining_members = members.copy()  # Restart order if exhausted
#
#         winner = remaining_members.pop(0)  # Assign winner in fixed order
#         winners.append((month, winner, payout_amount))
#
#         details[month] = {"winner": winner, "payout": payout_amount, "contributions": {}}
#
#         for member in members:
#             if member == winner:
#                 contributions[member] = monthly_contributions[month - 1]  # Winner pays the respective month's amount
#             elif member in [win[1] for win in winners]:  # If already won before
#                 contributions[member] = base_contribution  # Fixed contribution after winning
#             else:
#                 contributions[member] = monthly_contributions[month - 1]
#
#             details[month]["contributions"][member] = contributions[member]
#             total_contributions[member] += contributions[member]  # Accumulate total contribution
#
#     return details, total_contributions
#
#
# if __name__ == "__main__":
#     members_list, months_duration = register_members()
#     payout_amount = int(input("Enter the fixed payout amount (should be multiple of 1000): "))
#
#     # Ensure payout amount is a multiple of 1000
#     if payout_amount % 1000 != 0:
#         print("Error: Payout amount must be a multiple of 1000.")
#     else:
#         chit_details, total_contributions = generate_chit_fund_details(members=members_list, months=months_duration,
#                                                                        payout_amount=payout_amount)
#
#         while True:
#             try:
#                 selected_month = int(
#                     input("Enter the month number to view details (1-{}), or 0 to exit: ".format(months_duration)))
#                 if selected_month == 0:
#                     break
#                 elif 1 <= selected_month <= months_duration:
#                     print("-" * 50)
#                     print(
#                         f"Month {selected_month}: Winner is {chit_details[selected_month]['winner']}, Receives: {chit_details[selected_month]['payout']}")
#                     print("-" * 50)
#
#                     for member in sorted(chit_details[selected_month]["contributions"],
#                                          key=lambda x: members_list.index(x)):
#                         print(f"{member} contributes: {chit_details[selected_month]['contributions'][member]}")
#                     print("-" * 50)
#                     print("Total Contributions of Members:")
#                     for member in members_list:
#                         print(f"{member} --------> {total_contributions[member]}")
#                 else:
#                     print(f"Invalid month. Please enter a number between 1 and {months_duration}.")
#             except ValueError:
#                 print("Invalid input! Please enter a valid number.")
# 3.
def register_members():
    members = []
    num_members = int(input("Enter number of members (equal to number of months): "))
    for i in range(num_members):
        name = input(f"Enter name of member {i + 1}: ")
        members.append(name)
    return members, num_members


def generate_chit_fund_details(members, months, payout_amount):
    winners = []
    remaining_members = members.copy()  # Use members in a fixed order
    base_contribution = payout_amount // 10  # 10% of payout amount
    # last_month_contribution = base_contribution // 2  # Last month is half of first month
    # decrement_step = (base_contribution - last_month_contribution) // (months - 1)
    last_month_contribution = (base_contribution // 2) // 10 * 10  # Ensure multiple of 10
    decrement_step = ((base_contribution - last_month_contribution) // (months - 1)) // 10 * 10  # Ensure multiple of 10

    # Create monthly contributions ensuring an even decrease
    monthly_contributions = [base_contribution - (i * decrement_step) for i in range(months)]
    monthly_contributions[-1] = last_month_contribution  # Ensure last month is exactly half

    contributions = {member: base_contribution for member in members}  # Initial contributions
    total_contributions = {member: 0 for member in members}  # Track overall payments
    details = {}

    for month in range(1, months + 1):
        if not remaining_members:
            remaining_members = members.copy()  # Restart order if exhausted

        winner = remaining_members.pop(0)  # Assign winner in fixed order
        winners.append((month, winner, payout_amount))

        details[month] = {"winner": winner, "payout": payout_amount, "contributions": {}}

        for member in members:
            if member == winner:
                contributions[member] = monthly_contributions[month - 1]  # Winner pays the respective month's amount
            elif member in [win[1] for win in winners]:  # If already won before
                contributions[member] = base_contribution  # Fixed contribution after winning
            else:
                contributions[member] = monthly_contributions[month - 1]

            details[month]["contributions"][member] = contributions[member]
            total_contributions[member] += contributions[member]  # Accumulate total contribution

    return details, total_contributions


if __name__ == "__main__":
    members_list, months_duration = register_members()
    payout_amount = int(input("Enter the fixed payout amount (should be multiple of 1000): "))

    # Ensure payout amount is a multiple of 1000
    if payout_amount % 1000 != 0:
        print("Error: Payout amount must be a multiple of 1000.")
    else:
        chit_details, total_contributions = generate_chit_fund_details(members=members_list, months=months_duration,
                                                                       payout_amount=payout_amount)

        while True:
            try:
                selected_month = int(
                    input("Enter the month number to view details (1-{}), or 0 to exit: ".format(months_duration)))
                if selected_month == 0:
                    break
                elif 1 <= selected_month <= months_duration:
                    print("-" * 50)
                    print(
                        f"Month {selected_month}: Winner is {chit_details[selected_month]['winner']}, Receives: {chit_details[selected_month]['payout']}")
                    print("-" * 50)

                    for member in sorted(chit_details[selected_month]["contributions"],
                                         key=lambda x: members_list.index(x)):
                        print(f"{member} contributes: {chit_details[selected_month]['contributions'][member]}")
                    print("-" * 50)
                    print("Total Contributions of Members:")
                    for member in members_list:
                        print(f"{member} --------> {total_contributions[member]}")
                else:
                    print(f"Invalid month. Please enter a number between 1 and {months_duration}.")
            except ValueError:
                print("Invalid input! Please enter a valid number.")
