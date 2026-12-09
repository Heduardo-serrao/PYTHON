## uma calculadora de calcula quanto a gorjeta fica para cada pessoa que comeu

print("welcome to the tip calculator \n")
bill = input("what was the total bill? ")
tip = input("how much tip would you like to give? 10, 12, or 15? ")
people_pay = input("how many people to split the bill? ")

total_bill = ((float(bill) * (int(tip) / 100) + float(bill)) / int(people_pay))
total_bill = round(total_bill, 2)

print(f"each person should pay : {total_bill}")
