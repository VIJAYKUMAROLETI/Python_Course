# Voting Eligibility
# If a person's age is 18 or above, display Eligible to vote; otherwise, display Not eligible to vote.
# Test Case 1
# Input: Age: 22
# Output: Eligible to vote
# Test Case 2
# Input: Age: 16
# Output: Not eligible to vote

age = int(input("Enter your age : "))
if age >= 18:
    print("candidate eligible for voting")
else:
    print("candidate not eligible for voting")