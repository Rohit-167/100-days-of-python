print("Welcome to the tip calculator")


bill = float (input("Please enter your bill:"))


tip = float (input("Tip you want to give:"))
Total_tip = bill + (bill * (tip / 100))


spilt = float (input("Number of people to spilt:"))
Final_spilt = Total_tip / spilt

print(f"Per Person Bill:{Final_spilt}")

