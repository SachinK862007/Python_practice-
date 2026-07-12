#exception error handling 1. ZeroDevisionError, 2. TypeError, 3. ValueError

try:

    num = print(input("Enter a num = "))
    print(1/num)
except ZeroDivisionError:           #this will execute for the ZeroDevisionError 
    print("You cant devide it by Zero")
except ValueError:                  #this will execute if there is ValueError
    print("Enter only number's please")
except TypeError:                      #this will exicute if there is any TypeError 
    print("ohh Fuck!")
except Exception:                   #this will execute if nonw of the above does not match to the type of error 
    print("I fuckedup!!!!!")
finally:                            #this will exicute even if there is no error 
    print("DO some cleanup here!")

