pan_num = input("Enter your PAN number: ").upper()
if len(pan_num) == 10:
    if pan_num[0:5].isalpha() and pan_num[5:9].isdigit() and pan_num[9].isalpha():
        print("Valid PAN number")
    else:
        print("Invalid PAN number")
else:
    print("Invalid PAN number")