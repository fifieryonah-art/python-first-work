# Ctegories of functions
# User-defined / Custom functions
# These are functions we create on our own
def add():
    num1, num2 = 20, 30

add()
#pre-defined functions
print()
# Pre-defined functions are that come with python so we dnt need to define them we just 
# Another name for pre-defined  functions is built in functions
# In both functions a static can be dynamic or static
# Static functions are functions that will always give you the same exact value whenever called upon
# The pop and the append are the most typical static functions
# dynamic functions
def sub(num1, num2):
    print(num1 - num2)

sub(20, 30)
sub(50,10)
# Dynamic functions are functions that will give you different results when you call them.
def mult(set1, set2):
    print(set1 * set2)

mult(10, 30)
mult(2, 50)

def div(set1, set2):
    print(set1 % set2)

div(200, 30)
div(50, 10)

def add(set1, set2):
    print(set1 + set2)

add(30, 60)

# Dynamic functions are functions with parameters and they except arguments.

