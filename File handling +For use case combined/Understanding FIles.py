"""
data = open("junk.txt") # Default is open for reading
for line in data: # Processes file line by line
    print(line[0:-1]) # Print the line without its final \n char
data.close()# Do not need the file any more
"""


infile = open("mean_temprature.txt", "r")

mean_temps = []
for line in infile:
    data = line.split(' ')
    mean_temp = float(data[3])
    mean_temps.append(mean_temp)

print(max(mean_temps))
infile.close()