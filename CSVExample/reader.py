import csv
with open('studentfinal.csv.csv','r',newline='') as f:
    r=csv.reader(f)
    for i in r:
        print(i)