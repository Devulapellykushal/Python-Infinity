class ChitFund:
    def __init__(self, total_amount, members):
        self.total_amount = total_amount
        self.members = members
        self.monthly_contribution = total_amount // members  # Each member pays 2500 initially
        self.winners = []  # List to track who has won

    def run_chit(self):
        contributions = {member: [] for member in range(1, self.members + 1)}
        payments = {member: 2500 for member in range(1, self.members + 1)}

        for month in range(1, self.members + 1):
            winner = month  # Winner is chosen sequentially
            self.winners.append(winner)

            for member in range(1, self.members + 1):
                if member in self.winners:
                    payments[member] = 3000  # After winning, contribution increases to 3000
                contributions[member].append(payments[member])

            print(f"Month {month}: Winner is Member {winner}")

        return contributions

    def display_contributions(self, contributions):
        print("\nFinal Contributions Table:")
        print(f"{'Member':<10}{'Payments'}")
        for member, payments in contributions.items():
            print(f"{member:<10}{payments}")

# Initialize the chit fund with 50,000 and 20 members
chit_fund = ChitFund(total_amount=50000, members=20)

# Run the chit fund
contributions = chit_fund.run_chit()

# Display the contributions
chit_fund.display_contributions(contributions)
