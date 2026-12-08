#  ATM Withdrawal
# If the withdrawal amount is less than or equal to the account balance, display Withdrawal successful; otherwise, display Insufficient balance.
# Test Case 1
# Input: Balance: 5000, Withdrawal: 2000
# Output: Withdrawal successful
# Test Case 2
# Input: Balance: 1500, Withdrawal: 2000
# Output: Insufficient balance

account_balance = int(input("Balance_amount  =  "))
withdraw_amount = int(input("Enter amount to withdraw = "))
if withdraw_amount <= account_balance :
    print("withdraw successful")
else:
    print("Insufficient balance")