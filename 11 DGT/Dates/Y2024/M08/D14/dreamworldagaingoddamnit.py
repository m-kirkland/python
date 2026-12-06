def dream_world():
    global my_rides #this or return
    rides=[80, "Log flume", 120, "Strato", 130, "Scary ride"]
    my_rides=[]
    height=int(input("Your height [cm]: "))
    
    i=0
    while i<len(rides):
        if height>=rides[i]:
            my_rides.append(rides[i+1])
        else:
            print("Sorry, you are too short for {}".format(rides[i+1]))
        i+=2

dream_world()

for ride in my_rides:
    print(f"You can go on the {ride}")
