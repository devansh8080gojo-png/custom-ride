print("pick your ride:")
print("1. bike")
print("2. car")

#take input 1 or 2
choice= int(input("pick your ride type:"))

#user entering option 1
if( choice== 1): #condition 1 outer if statment
    print("pick which bike type you would like")
    print("1. road bike")
    print("2. scooter")
    
#condition for selecting a bike
    choice2=int(input("enter four choice 2:"))
    if choice2==1:
     print("you have selected road bike")
    else:
     print("you have selcted scooter")

#user entering option 2
if( choice==2 ): #outer elif statment
    print("what type of car")
    print("1. sedan")
    print("2. SUV")
    choice3=int(input("input your car type"))
    if choice3==1: #inner if statment
     print("you have selected sedan")
    else:
     print("you have sellected SUV")

else:
    print("wrong choice")