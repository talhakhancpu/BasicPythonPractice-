# function 1 that print greater when greater than 10 else less than or equal to 

def num_test(x):
    if x>10:
        return("Greater than 10")
    elif x<10:
        return("Less than 10")
    else:
        return("Equal to 10")
print(num_test(40))

# function 2 that reverse the string 

def reverse(name):
    print(name[::-1])
reverse('quratulain')

# function 3 that return maximum number between 0 and 1000

def maximum():
    list =range(0,1001)
    flist= max(list)
    return flist
print("maximum value:",maximum())

# function 4 that return the no.of digits in an integer

def integer():
    x=input("enter number")
    return(len(x))
integer()
print("no of digits:",integer())

# function 5  that give original as well as reverse string when function call

def string_mirror(name):
     a=(name[::-1])
     print(a,name)
string_mirror("Hamza")