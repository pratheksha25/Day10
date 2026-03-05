import csv
with open("Day10/StudentsData.csv",'w') as data:
    writer=csv.writer(data)
    writer.writerow(["S.No","Name","Dept"])
    writer.writerow([1,"pratheksha","AI&DS"])
    
