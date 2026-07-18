# working with csv files in python 
import csv
with open("data.csv", "r") as f:
    read = csv.reader(f)

    #next(read) # skip the header row

    with open("data2.csv", "w") as f2:
        write = csv.writer(f2, delimiter = "\t")

        for i in read:
            write.writerow(i)

    #for i in read:
    #    print(i[2])