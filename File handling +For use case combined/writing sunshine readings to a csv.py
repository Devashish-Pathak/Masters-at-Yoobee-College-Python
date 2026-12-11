# reading the original sunshine data file
with open("sunshine_output.csv", "r", encoding="utf-8") as file:
    lines = file.readlines()

# Define the starting row of the data
first_row = 1

# writing the extracted data into a new CSV file
with open("sunshine_output1.csv", "w", encoding="utf-8") as output:
    output.write("month,day,sunshine_hours\n")

    for line in lines[first_row:]:
        if line.strip() == "":
            break

        fields = line.strip().split(",")
        date = fields[1]
        month = int(date[4:6])
        day = int(date[6:8])
        sunshine = float(fields[3])

        output.write(f"{month},{day},{sunshine:.3f}\n")