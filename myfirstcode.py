#normal function

def sum(num1, num2):
    print(num1+num2)

sum(7,8)
sum(23,12)
sum(70,80)
sum(45,67)
sum(75,85)

#recursive function
def countdown(n):
    if n==0:
        print("Go")
    else:
        print(n)
        countdown(n-1)

    countdown(10)