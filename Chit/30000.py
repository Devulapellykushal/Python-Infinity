# import random
#
#
# def register_members():
#     members = []
#     num_members = int(input("Enter number of members: "))
#     for i in range(num_members):
#         name = input(f"Enter name of member {i + 1}: ")
#         members.append(name)
#     return members
#
#
# def generate_chit_fund_details(members, months):
#     winners = []
#     remaining_members = members.copy()
#     random.shuffle(remaining_members)  # Shuffle winners list initially
#     monthly_contributions = [3000, 2900, 2800, 2700, 2600, 2500, 2400, 2300, 2200, 2100, 2000, 1900]
#     contributions = {member: 3000 for member in members}  # Initial contributions
#     total_contributions = {member: 0 for member in members}  # Track overall payments
#     details = {}
#
#     for month in range(1, months + 1):
#         if not remaining_members:
#             remaining_members = members.copy()
#             random.shuffle(remaining_members)  # Reshuffle the winners for a new cycle
#
#         winner = remaining_members.pop(0)  # Assign winner in shuffled order
#         payout_amount = 30000  # Fixed payout amount
#         winners.append((month, winner, payout_amount))
#
#         details[month] = {"winner": winner, "payout": payout_amount, "contributions": {}}
#
#         for member in members:
#             if member == winner:
#                 contributions[member] = monthly_contributions[month - 1]  # Winner pays the respective month's amount
#             elif member in [win[1] for win in winners]:  # If already won before
#                 contributions[member] = 3000  # Fixed to 5000 after winning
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
#     members_list = register_members()
#     months_duration = 12  # Fixed to 12 months as per provided pattern
#     chit_details, total_contributions = generate_chit_fund_details(members=members_list, months=months_duration)
#
#     while True:
#         selected_month = int(input("Enter the month number to view details (1-12) or 0 to exit: "))
#         if selected_month == 0:
#             break
#         elif 1 <= selected_month <= 12:
#             print(
#                 f"Month {selected_month}: Winner is {chit_details[selected_month]['winner']}, Receives: {chit_details[selected_month]['payout']}")
#             for member in sorted(chit_details[selected_month]["contributions"], key=lambda x: members_list.index(x)):
#                 print(f"{member} contributes: {chit_details[selected_month]['contributions'][member]}")
#
#             print("\nTotal Contributions of Members:")
#             for member in members_list:
#                 print(f"{member}: {total_contributions[member]}")
#         else:
#             print("Invalid month. Please enter a number between 1 and 12.")
def register_members():
    members = []
    num_members = int(input("Enter number of members: "))
    for i in range(num_members):
        name = input(f"Enter name of member {i + 1}: ")
        members.append(name)
    return members


def generate_chit_fund_details(members, months):
    winners = []
    remaining_members = members.copy()  # Use members in a fixed order
    monthly_contributions = [3000, 2900, 2800, 2700, 2600, 2500, 2400, 2300, 2200, 2100, 2000, 1900]
    contributions = {member: 3000 for member in members}  # Initial contributions
    total_contributions = {member: 0 for member in members}  # Track overall payments
    details = {}

    for month in range(1, months + 1):
        if not remaining_members:
            remaining_members = members.copy()  # Restart the order if exhausted

        winner = remaining_members.pop(0)  # Assign winner in fixed order
        payout_amount = 30000  # Fixed payout amount
        winners.append((month, winner, payout_amount))

        details[month] = {"winner": winner, "payout": payout_amount, "contributions": {}}

        for member in members:
            if member == winner:
                contributions[member] = monthly_contributions[month - 1]  # Winner pays the respective month's amount
            elif member in [win[1] for win in winners]:  # If already won before
                contributions[member] = 3000  # Fixed to 5000 after winning
            else:
                contributions[member] = monthly_contributions[month - 1]

            details[month]["contributions"][member] = contributions[member]
            total_contributions[member] += contributions[member]  # Accumulate total contribution

    return details, total_contributions


if __name__ == "__main__":
    members_list = register_members()
    months_duration = 12  # Fixed to 12 months as per provided pattern
    chit_details, total_contributions = generate_chit_fund_details(members=members_list, months=months_duration)

    while True:
        selected_month = int(input("Enter the month number to view details (1-12) or 0 to exit: "))
        if selected_month == 0:
            break
        elif 1 <= selected_month <= 12:
            print("-"*50)
            print(
                f"Month {selected_month}: Winner is {chit_details[selected_month]['winner']}, Receives: {chit_details[selected_month]['payout']}")
            print("-"*50)

            for member in sorted(chit_details[selected_month]["contributions"], key=lambda x: members_list.index(x)):
                print(f"{member} contributes: {chit_details[selected_month]['contributions'][member]}")
            print("-"*50)
            print("Total Contributions of Members:")
            for member in members_list:
                print(f"{member} --------> {total_contributions[member]}")
        else:
            print("Invalid month. Please enter a number between 1 and 12.")
