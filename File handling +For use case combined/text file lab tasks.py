# reading the text file
with open("story.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

# Task 1: printing the first five lines
print("First five lines:")

for line in lines[:5]:
    print(line.rstrip())

# Task 2: counting lines containing "fairy"
count = 0

for line in lines:
    if "fairy" in line.lower():
        count += 1

print("Number of lines containing fairy:", count)

# Task 3: writing the count to summary.txt
with open("summary.txt", "w", encoding="utf-8") as file:
    file.write(str(count))

# Task 4: reading and verify summary.txt
with open("summary.txt", "r", encoding="utf-8") as file:
    print("Count saved in summary.txt:", file.read())