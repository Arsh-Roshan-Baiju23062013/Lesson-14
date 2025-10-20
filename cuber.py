def c(number):
    return number*number*number
def sq3(number):
    if number%3==0:
        return c(number)
    else:
        return False
print(sq3(9))
print(sq3(4))