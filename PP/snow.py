Total_snow = 0.0
Days = 0
Unused_days = 0
Snowfall_values = [0] * 100
counter = 0
measurement_counter = 0

snowfall = float(input("Enter snowfall (in cm, 0 to stop): "))

while snowfall != 0:
    while snowfall < 0 or snowfall > 60:
        print("Try again. Value must be between 0 and 60.")
        snowfall = float(input("Enter snowfall (in cm, 0 to stop): "))

    Days += 1
    if snowfall >= 0.5:
        Total_snow += snowfall
        measurement_counter += 1
        Snowfall_values[counter] = snowfall
        counter += 1
    else:
        Unused_days += 1

    snowfall = float(input("Enter snowfall (in cm, 0 to stop): "))

if Total_snow < 10 or Days < 5:
    print("Not enough data for analysis.")
else:
    average = Total_snow / measurement_counter
    average = round(average, 2)
    print("The number of days snowfall lasted was:", Days)
    print(Unused_days, "days were not included in the calculations")
    print("The", measurement_counter, "stored measurements were as follows:")
    for i in range(counter):
        print(Snowfall_values[i])
    print("The average of the stored measurements is:", average)
    
