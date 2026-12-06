#Creating a file
'''#1->> only creates a file
open("hello.txt","x")
#2->> can create file and write something
file = open("khelo.txt","w")
data = input("What u want to write :- ")
file.write(data)
#3->> already existing

file = open("khelo.txt","r")
print(file.read())
file = open("khelo.txt","a") #3->> Apend add new line or elements to this file
data = input("What u want to write ->> ")
file.write(data)
file = open("khelo.txt","r")
print(file.read())

# Always use WITH ->it automatically closes the file , even if error occurs 
# WRITINNG 
with open("hello.txt","a") as f:
    f.write(" " + "i want to see if it is working or not!!!")
#READING
with open("hello.txt","r") as f:
    print(f.read())
#APPEMDING
with open("hello.txt","a") as f:
    f.write("\n Added a new line!!")'''



