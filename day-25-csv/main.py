# with open("weather_data.csv", "r") as csv_file:
#     data = csv_file.readlines()
#
# print(data)

# import csv
#
# with open("weather_data.csv") as csv_file:
#     data = csv.reader(csv_file)
#
#     temperatures = []
#     for row in data:
#         if row[1] != "temp":
#             temperature = int(row[1])
#             temperatures.append(temperature)
#     print(temperatures)

import pandas
SQUIRREL_DATA = "2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv"
data = pandas.read_csv(SQUIRREL_DATA)

print(data)