def age_category(year_of_birth):
    current_year = 2026
    age = current_year - year_of_birth

    if age <= 12:
        category = "Child"
    elif age <= 19:
        category = "Teenager"
    elif age <= 59:
        category = "Adult"
    else:
        category = "Senior Citizen"

    return age, category


yob = int(input("Enter year of birth: "))
age, category = age_category(yob)

print("Age:", age)
print("Category:", category)