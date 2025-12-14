#ex1
print("Hello, World!\n"*3)

#ex2
x=(99^3)*8
print(x)

#ex3
5 < 3 #false
3 == 3 #true
3 == "3" #false
"3" > 3 #false
"Hello" == "hello" #false   

#ex4
computer_brand="apple"
info="I have a "+computer_brand+" computer."
print(info) 

#ex5
name="eden"
age=22
shoe_size=37
info="My name is " + name + ", I am " + str(age) + " years old and my shoe size is " + str(shoe_size) + "."
print (info)

#ex6
a=2
b=6         
if a > b:
    print("Hello, World!")
else:
    print("b is smaller than a")    

#ex7
nb= int(input("Enter a number: "))
if nb % 2 == 0:
    print("Even")
else:
    print("Odd")    

#ex8
name=str(input("Enter your name: "))
myName="Eden"
if name.lower() == myName.lower():
    print("Hello, it's crazy we have the same name " + name + "!")
else:
    print("You don't have a grat name, " + name + ".")      

#ex9
height=float(input("Enter your height in cm: "))
if height >= 145:
    print("You are tall enough to ride the rollercoaster!")
else:       
    print("Sorry, you need to grow some more before you can ride.") 
    