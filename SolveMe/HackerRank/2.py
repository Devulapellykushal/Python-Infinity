# Find the Runner-Up Score!
n=int(input("How many players do you have:"))
print("Enter player score:")
scores=list(map(int,input().split()))
rup=sorted(set(scores))[-2]
print("Runner Up Score is:",rup)
