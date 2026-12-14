with open("de.txt","w") as file:
    file.write("this is the same text for this method")
with open("de.txt","r") as file:
    print(file.read())

#with cse
with open("employee.csv","w")as file:
    file.write("id,name,dept\n")
    file.write("l1,joy,cse\n")
    file.write("l2,ram,it\n")
    file.write("l3,sam,mech\n")

#seek

with open("employee.csv","r")as file:
    file.seek(5)
    print(file.read())
#tell
with open("de.txt","r") as file:
    print(file.tell())