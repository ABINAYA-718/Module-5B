import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import csv
header=['Name','Age','Site','Location']
d=eval(input())
with open("write_to_csv.csv",'w') as file:
    writer=csv.writer(file)
    writer.writerow(header)
    writer.writerows(d)
rows=[]
