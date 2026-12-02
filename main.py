
# Student Marks Calculator

maths = float(input("Enter Mathematics marks: "))
physics = float(input("Enter Physics marks: "))
chemistry = float(input("Enter Chemistry marks: "))

# Calculate total
total = maths + physics + chemistry

# Calculate average
average = total / 3

# Calculate grade
if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

# Display result
print("\n----- STUDENT RESULT -----")
print("Mathematics:", maths)
print("Physics:", physics)
print("Chemistry:", chemistry)
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
