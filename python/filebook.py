import csv

with open("filebook.csv","w",newline="") as file
    writer = csv.write(file)

    writer.writerow(["Name","Age","City"]) # Header
    writer.writerow(["Sri",20,"Hyderabad"])
    writer.writerow(["Ravi",22,"Chennai"])
