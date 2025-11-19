def register_members():
    members = []
    num_members = int(input("Enter number of members: "))
    for i in range(num_members):
        name = input(f"Enter name of member {i + 1}: ")
        members.append(name)
    return members


def generate_chit_fund_details(members, months):
    monthly_contributions = [3000, 2900, 2800, 2700, 2600, 2500, 2400, 2300, 2200, 2100, 2000, 1900]
    total_contributions = {member: 0 for member in members}  # Track overall payments
    details = {}

    for month in range(1, months + 1):
        payout_amount = 30000  # Fixed payout amount
        details[month] = {"payout": payout_amount, "contributions": {}}

        for member in members:
            contribution = monthly_contributions[month - 1] if month <= len(monthly_contributions) else 3000
            details[month]["contributions"][member] = contribution
            total_contributions[member] += contribution  # Accumulate total contribution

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
            print(f"Month {selected_month}: Receives: {chit_details[selected_month]['payout']}")
            for member in sorted(chit_details[selected_month]["contributions"], key=lambda x: members_list.index(x)):
                print(f"{member} contributes: {chit_details[selected_month]['contributions'][member]}")

            print(f"\nTotal Contributions till Month {selected_month}:")
            for member in members_list:
                total_till_selected = sum(
                    chit_details[m]["contributions"][member] for m in range(1, selected_month + 1))
                print(f"{member}: {total_till_selected}")
        else:
            print("Invalid month. Please enter a number between 1 and 12.")