age = int(input("Enter your age: "))

weight = float(input("Enter your weight in kg: "))

name = input("enter the person name:")

if age >= 18 and age <= 65 and weight >= 50:

    status = "Eligible for blood donation."
else:

    status = "Not eligible for blood donation."

    print("\n---Blood Donation Eligibility Check---")

    print("\n Age: ", age)

    print(" Weight: ", weight)

    print(" Status: ", status)

    print(" Name: ", name)
