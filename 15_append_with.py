f = open("15_file_write_02.txt","a")
string1 = "\nbleach mast anime hai"
f.write(string1)
string2 = "\none punch man dekhni h be"
f.write(string2)
f.close()

#close kre bina bhi ham with use kro colse kr skte h
with open("15_file_write_02.txt") as f:
    print(f.read())



