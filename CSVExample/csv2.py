
import csv
with open('studenttop1.csv','r',newline='') as file:
    r=csv.reader(file)
    for i in r:
        print(i)