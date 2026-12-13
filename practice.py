
# name = "Faisal Akram"
# age = int(input ("enter your age plz"))

# if age >= 15:
#     print( name, "you are eligible to enter the door")
# else:
#     print( name , "  sorry you are not elible to enter the door")

    


# color = input("enter color");

# if color == "red":
#     print("stop the car")
# elif color == "green":
#     print("run the slowly")
# elif color == "yellow":
#     print("Go ahead")
# else:
#     print("sorry your color is not matched the requirments")


# age = int(input("enter your age"))

# if age <13: 
#     print("You are child")
# elif age >=13 and age  <18: 
#     print("you are tenger")
# elif age >=18:
#     print("You are adult")
# else:
#     print("you are not meet the age criteria")

# # OOD EVEN PROGRAM

# n = int(input("enter your number"))

# if (n % 2 == 0):
#     print(" even");
# else:
#     print("odd")


# # Nestes//

# username = input("enter username ")
# password = input("enter password ")

# if(username == "admin" and password == "pass"):
#     print("Succes")
# else:
#     if(username == "pass"):
#         print("Wrong")
#     else:
#         print("Invalid Credintials")


# match

color = input("enter traffic color ")

match color:
    case "Red":
        print("Stop")
    case "Yellow":
        print("Slowly drive")
    case "Green":
        print("GO")     
    case _:
         print("Wrong color")

