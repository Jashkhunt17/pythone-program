userName = input("enter your user name:")
passWord = input("enter your passWord:")

if(userName == "admin" and passWord == "pass"):
    print("You are loogedIn")
    
# if pass and username is blanked than it run
elif(userName == "" and passWord == ""):
    print("Write your username and password")

# it is nested if statment.
else:    
    # if username is wrong than it is going to run
    if(userName != "user"):
        print("Wrong username enter right username")
        
        #if passWord is wrong than it is going to run
    else:
        print("Your password is wrong enter right password")
