# reading the text file
with open("story.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

# task 1: printing the first five lines
print("First five lines:")

for line in lines[:5]:
    print(line.rstrip())

# task 2: counting lines containing "fairy"
count = 0

for line in lines:
    if "fairy" in line.lower():
        count += 1

print("Number of lines containing fairy:", count)

# task 3: writing the count to summary.txt
with open("summary.txt", "w", encoding="utf-8") as file:
    file.write(str(count))

# task 4: reading and verify summary.txt
with open("summary.txt", "r", encoding="utf-8") as file:
    print("Count saved in summary.txt:", file.read())