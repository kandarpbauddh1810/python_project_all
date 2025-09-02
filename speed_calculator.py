from time import *
import random as r



def mistake(par,user):
    error = 0
    for i in range(len(par)):
        try:
            if par[i] != user[i]:
                error = error + 1
        except:
            error = error + 1
    return error


def speed_t(time_s,time_e,userinput):
    time_delay = time_e - time_s
    time_r = round(time_delay,2)
    speed = len(userinput) / time_r
    return round(speed)


test = ["My name is kandarp.","I am Learnning Data Science in Tops"]
test_t = r.choice(test)
print(test_t)
time_1 = time()
testinput = input("Enter Word: ")
time_2 = time()
     

print('speed: ',speed_t(time_1,time_2,testinput),'w/sec')
print('Error: ',mistake(test_t,testinput))
