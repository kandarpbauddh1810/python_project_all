# Using Regular Expression(Regex)
import re #import re module 


mail_cond = "^[a-z]+[\._]?[a-z 0-9]+[@]\w+[.]\w{2,3}$" #this all condition to check the mail id

email = input("Enter Your Email: ") # user input
if re.search(mail_cond,email): #regex search function it is search whole string also using if\else condition
    print("Right Mail")
else:
    print("Wrong Mail")




# this is manually check the mail id

email = input("Entre Your Email: ")
k,j,d = 0,0,0
if len(email) >= 6:
    if email[0].isalpha():
        if ("@" in email) and (email.count("@")==1):
            if (email[-4]==".") ^ (email[-3]=="."):
                for i in email:
                    if (i == i.isspace()):
                        k = 1
                    elif i.isalpha():
                        if i == i.upper():
                            j = 1   
                    elif  i.isdigit():
                        continue
                    elif i =="_" or i =="." or i=="@":
                        continue
                    else:
                        d = 1 

                if k == 1 or j ==1 or d == 1:
                    print("Wrong Email 5 your email is write in space")

                else:
                    print("Right Email")

            else:
                print("Wrong Email 4 email ending . is not on index -4 or -3")

        else:
            print("Wrong Email 3 your @ is many times in email")


    else:
        print("Wrong Email 2 your frist letter is not alphabet")

else:
    print("Wrong Email 1 your email length is too small")







