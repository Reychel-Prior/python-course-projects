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

fur_colors = data["Primary Fur Color"].tolist()
print(fur_colors)
gray = 0
cinnamon = 0
black = 0
for fur in fur_colors:
    if fur == "Gray":
        gray += 1
    elif fur == "Cinnamon":
        cinnamon += 1
    elif fur == "Black":
        black += 1

# print(f"Gray: {gray}")
# print(f"Cinnamon: {cinnamon}")
# print(f"Black: {black}")

new_data = {
    "Fur color": ["grey", "cinnamon", "black"],
    "Count": [gray, cinnamon, black]
}

new_dataframe = pandas.DataFrame(new_data)
print(new_dataframe)
