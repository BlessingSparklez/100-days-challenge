# height = input("1.75\n")
# weight = input("80\n")

# # print(height)

# bmi = int(weight) / float(height) ** 2 
# bmi_as_int = int(bmi)
# print(bmi_as_int)


# Exercise 1 — BMI + Category

# Write a program that:

# Asks the user for their height in meters.
# Asks the user for their weight in kg.
# Calculates their BMI.
# Converts the BMI to an integer.
# Prints the BMI.

# Then add this requirement:

# Print "Underweight" if BMI is below 18.5
# Print "Normal" if BMI is between 18.5 and 24.9
# Print "Overweight" if BMI is between 25 and 29.9
# Print "Obese" if BMI is 30 or above.


# height = input("1.75\n")
# weight = input("80\n")

# bmi = float(weight) / float(height) ** 2
# bmi_as_int = int(bmi)

# if bmi_as_int >= 25 and bmi_as_int < 30:
#     print("Overweight")

# print(bmi_as_int)


# print(round(100000 / 525))


# Live in weeks

# age = input()

# age_as_int = int(age)

# years_remaining = 90 - age_as_int 
# days_remaining = years_remaining * 365
# weeks_remaining = years_remaining * 52
# months_remaining = years_remaining * 12

# message = f"You have {days_remaining} days, {weeks_remaining} weeks, and {months_remaining} months left."

# print(message)


# xercise 1 — Age Calculator

# Write a program that:

# Asks the user for their current age.
# Calculates how old they will be in 10 years.
# Prints the result using an f-string.


# age = input()

# age_int = int(age)

# years_in_10 = 10 + age_int

# message = f"you will be {years_in_10} in 10 years."

# print(message)


#  Exercise 2 — Age in Different Units

# Now let's increase the difficulty.

# Write a program that:

# Asks the user for their age.
# Calculates their age in months.
# Calculates their age in weeks.
# Calculates their age in days.
# Prints all three in one sentence.

# Use:

# 1 year = 12 months
# 1 year = 52 weeks
# 1 year = 365 days


# age = int(input())

# age_as_int = int(age)

# # age_remaining = 20 + age_as_int
# cal_in_months = age * 12
# cal_in_weeks = age * 52
# cal_in_days = age * 365

# giver = f"you are approximately {cal_in_months} months, {cal_in_weeks} weeks, and {cal_in_days} days old."

# print(giver)


# Exercise 3 — Future Age Calculator

# Now let's make it harder.

# Write a program that:

# Asks for the user's current age.
# Asks how many years into the future they want to calculate.
# Calculates their future age.
# Calculates how many months that future age represents.
# Calculates how many days that future age represents.
# Prints everything in one sentence.



# Age = input("Current_Age ")
# Future_Age = input("Future_Years ")

# cal_in_years = int(Future_Age) + int(Age)

# cal_in_months = cal_in_years * 12
# cal_in_days = cal_in_years * 365

# solution = f"In {Future_Age} years, \nYou will be {cal_in_years} years old, which is approximately {cal_in_months} months, {cal_in_days} days."

# print(solution)


 
"""def bmi():

    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in m: "))

    bmi = round(weight / height ** 2)

    if bmi < 18.5:
        print(f"your bmi is {bmi}, you're under weight.")
    elif bmi < 25:
        print(f"your bmi is {bmi}, you're normal weight.")
    elif bmi < 30:
            print(f"your bmi is {bmi}, you're over weight.")
    elif bmi < 35:
            print(f"your bmi is {bmi}, you're Obese!.")
    else:
        print(f"your bmi is {bmi}, you're clinically OBESE.")

    
bmi()"""





# we can round with round

def bmi():
     
    weight = float(input("What is your weight in kg:-> "))
    height = float(input("What is height in m:-> "))

    bmi = round(weight / height ** 2)

    if bmi < 18.5:
        print(f' your bmi is {bmi}, you are underweight.')
    elif bmi < 25:
        print(f"Your bmi is {bmi}, you are of normal weight.")
    elif bmi < 30:
        print(f"your bmi is {bmi}, you are an overweight.")
    elif bmi < 35:
        print(f"your bmi is {bmi}, you are OBESE!")
    else:
        print(f"your bmi is {bmi}, you are CLINICALLY OBESE.")

bmi()

