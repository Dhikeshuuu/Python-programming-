def grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "Fail"


name = input("Enter name: ")
marks = []

while len(marks) < 5:
    try:
        m = int(input("Enter marks: "))
    except ValueError:
        print("Error: Please enter a whole number.")
        continue

    if 0 <= m <= 100:
        marks.append(m)
    else:
        print("Error: Marks must be between 0 and 100.")

total = sum(marks)
avg = total / 5

print("\nName:", name)
print("Total:", total)
print("Average:", avg)
print("Grade:", grade(avg))
