# ==============================
# 00772_clinic.py
# College Clinic Management System
# ==============================

# Task 1.2
def calculate_fee(category):
    category = category.lower()

    if category == "student":
        return 100
    elif category == "staff":
        return 200
    elif category == "visitor":
        return 500
    else:
        return 0


# Task 1.1 and Task 1.5
name = input("Enter patient's name: ")

while True:
    try:
        age = int(input("Enter patient's age: "))

        if age <= 0:
            print("Age must be a positive whole number.")
        else:
            break

    except ValueError:
        print("Invalid input! Please enter a numeric age.")

category = input("Enter patient category (student/staff/visitor): ").lower()

fee = calculate_fee(category)

if fee == 0:
    print("Invalid patient category.")
else:
    print(f"Consultation Fee: KES {fee}")

# ==============================
# Task 1.3
# ==============================

print("\nPatient Categories and Fees")

categories = [
    "student",
    "staff",
    "visitor",
    "student",
    "guest"
]

for item in categories:
    fee = calculate_fee(item)
    print(item, "-> KES", fee)

# ==============================
# Task 1.4
# ==============================

patients = {
    "Alice": ["student", calculate_fee("student")],
    "Brian": ["staff", calculate_fee("staff")],
    "Carol": ["visitor", calculate_fee("visitor")]
}

new_name = input("\nEnter new patient name: ")
new_category = input("Enter new patient category: ").lower()

patients[new_name] = [new_category, calculate_fee(new_category)]

print("\nPatient Records")

for patient, details in patients.items():
    print("Name:", patient)
    print("Category:", details[0])
    print("Fee: KES", details[1])
    print("----------------------")