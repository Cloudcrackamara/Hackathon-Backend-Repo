import all_functions 
from all_functions import add_user
from all_functions import add_user as fn 
import all_functions as mn 
from all_functions import *

#8-16
all_functions.add_user("amara","ekwebelem",location="lagos state")

all_functions.add_user("obi","onwa", profession="trader");

fn("john","wick",profession="actor")

mn.add_user("chidimma","Rita",height="6ft")

all_functions.add_user("goat","fowl",product="protein")

#8-17
def add_user(user, username, **kwargs):
    """Add a new user to the users dictionary using keyword arguments."""
    
    
def profile_build(firstname, religion ='Christain'):
    """This function describes user profile"""
    

def greet_user(first_name, last_name, age):
    """This function greets users"""
    print(f"Hello {first_name} {last_name}")
    print(f"You are {age} years old")