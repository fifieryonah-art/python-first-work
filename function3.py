# How do functions communicate 
#functions communicate
def salary():
    gross = 20000000
    return 1000000

def tax():
    return salary() * 0.3

print(tax())