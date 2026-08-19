# # Guest names stored in variables
guest_one = "Chinwe"
guest_two = "Jenny"
guest_three = "Rita"

# # 3-4: 
invites = [guest_one, guest_two, guest_three]

print("Original invitations:")

for guest in invites:
    print(f"Hello {guest}, you are invited to dinner!")


# # 3-5: 

guest_who_cant_come = guest_two
new_guest = "Stephanie"

print(f"Unfortunately, {guest_who_cant_come} can't make it to dinner.")


invites[1] = new_guest

print("New invitations:")

for guest in invites:
    print(f"Hello {guest}, you are invited to dinner!")



print("Good news! I found a bigger dinner table!")

new_guest_beginning = "Peter"
new_guest_middle = "David"
new_guest_end = "Victor"


invites.insert(0, new_guest_beginning)


invites.insert(2, new_guest_middle)


invites.append(new_guest_end)

print("New set of invitations:")

for guest in invites:
    print(f"Hello {guest}, you are invited to dinner!")


# # 3-7: 

print("Unfortunately, the new dinner table won't arrive in time.")
print("I can invite only two people for dinner.")

while len(invites) > 2:
    removed_guest = invites.pop()
    print(f"Sorry {removed_guest}, I can't invite you to dinner.")

print("The following guests are still invited:")

for guest in invites:
    print(f"{guest}, you are still invited to dinner!")


del invites[0]
del invites[0]

print("Final guest list:")
print(invites)

#page 113

vacation_choice = ["Hawaii","Spain","Maldives","Tanzania","Canada"]
print(vacation_choice)


print("Original order:")
print(vacation_choice)

print("Alphabetical order:")
print(sorted(vacation_choice))


print("Original list after sorted():")
print(vacation_choice)


print("Reverse-alphabetical order:")
print(sorted(vacation_choice, reverse=True))


print("Original list after reverse sorted():")
print(vacation_choice)



vacation_choice.reverse()
print(vacation_choice)


vacation_choice.reverse()

print("List after reverse() again:")
print(vacation_choice)


vacation_choice.sort()

print("List after sort():")
print(vacation_choice)

vacation_choice.sort(reverse=True)

print("List after sort(reverse=True):")
print(vacation_choice)

#Dinner Guest
next_guests =["Obi","Ada","John wick","Chadwick","APF"]
num_of_inivited_guests = len(next_guests)
print(num_of_inivited_guests)

#3.10
thoughts =["Rivers","Cars","Ocean","Flower","Phones"]
thoughts.sort
print(thoughts)

thoughts.pop()
print(thoughts)

thoughts.append("Goat")
print(thoughts)

number=len(thoughts)
print(number)

#134
range(1,21)
for i in range(1,21):
    print(i)

range(1,1000001)
for i in range(1,1000001):
    print(i)

list(range(1,1000000))
for i in range(1,1000000):
    print(i)

numbers = list(range(1, 1000001))

print(min(numbers))
print(max(numbers))
print(sum(numbers))

odd_numbers = list(range(1, 21, 2))

for number in odd_numbers:
    print(number)
    
    
multiples_of_three = list(range(3, 31, 3))

for number in multiples_of_three:
    print(number)
 
    
cubes = []

for number in range(1, 11):
    cube = number ** 3
    cubes.append(cube)

for cube in cubes:
    print(cube)
    
cubes = range(1,11)
for number in range(1,11):
 cube = number **3
 cubes.append(cube)
 
 for cube in cubes:
     print(cube)

cubes = [number ** 3 for number in range(1, 11)]

print(cubes)

#4-10. Slices:===================================================================== 
items = ['Pen', 'needle', 'mouse', 'book', 'phone'] 
print("The first three items in the lists are:")
for item in items[:3]: 
    print(item.title())
    
print("Three items from the middle of the lists are:")
for item in items[1:4]: 
    print(item.title())
    
print("The last three items in the list are:")
for item in items[2:]: 
    print(item.title())

# 4-11. My Pizzas, Your Pizzas
pizzas = ['pepperoni', 'chicken', 'cheese']

friend_pizzas = pizzas[:]

pizzas.append('hawaiian')
friend_pizzas.append('vegetable')

print("My favorite pizzas are:")

for pizza in pizzas:
    print(pizza.title())

print("\nMy friend's favorite pizzas are:")

for pizza in friend_pizzas:
    print(pizza.title())
    
    
# 4-13. Buffet: 
    
foods = ('rice', 'chicken', 'beans', 'salad', 'fish')

print("The restaurant offers:")

for food in foods:
    print(food)


foods[0] = 'pasta'


foods = ('rice', 'pasta', 'beans', 'pizza', 'burger')

print("\nThe restaurant's revised menu is:")

for food in foods:
    print(food)

#5-1. Conditional Tests: 
# Tests for equality and inequality with strings

language = 'igbo'

print("Is language == 'igbo'? I predict True.")
print(language == 'igbo')

print("\nIs language != 'igbo'? I predict False.")
print(language != 'igbo')


# # Tests using the lower() method

name = 'AMARA'

print("\nIs name.lower() == 'amara'? I predict True.")
print(name.lower() == 'amara')

print("\nIs name.lower() == 'john'? I predict False.")
print(name.lower() == 'john')


# # Numerical tests

age = 25

print("\nIs age == 25? I predict True.")
print(age == 25)

print("\nIs age != 25? I predict False.")
print(age != 25)

print("\nIs age > 20? I predict True.")
print(age > 20)

print("\nIs age < 20? I predict False.")
print(age < 20)

print("\nIs age >= 25? I predict True.")
print(age >= 25)

print("\nIs age <= 20? I predict False.")
print(age <= 20)


# # Tests using 'and'

age = 25
has_id = True

print("\nIs age > 18 and has_id == True? I predict True.")
print(age > 18 and has_id == True)

print("\nIs age < 18 and has_id == True? I predict False.")
print(age < 18 and has_id == True)


# # Tests using 'or'

country = 'Nigeria'

print("\nIs country == 'Nigeria' or country == 'Ghana'? I predict True.")
print(country == 'Nigeria' or country == 'Ghana')

print("\nIs country == 'USA' or country == 'UK'? I predict False.")
print(country == 'USA' or country == 'UK')


# # Test whether an item is in a list

fruits = ['apple', 'banana', 'orange']

print("\nIs 'banana' in fruits? I predict True.")
print('banana' in fruits)

print("\nIs 'mango' in fruits? I predict False.")
print('mango' in fruits)


# # Test whether an item is NOT in a list

print("\nIs 'mango' not in fruits? I predict True.")
print('mango' not in fruits)

print("\nIs 'apple' not in fruits? I predict False.")
print('apple' not in fruits)


#Page 171==================================================

alien_color = 'green'

if alien_color == 'green':
    print("The player just earned 5 points!")
    alien_color = 'red'

if alien_color == 'green':
    print("The player just earned 5 points!")
    
#     # 5-4
alien_color = 'green'

if alien_color == 'green':
    print("The player just earned 5 points ")
else:
    print("The player just earned 10 points.")


# # Version that runs the else block
alien_color = 'red'

if alien_color == 'green':
    print("The player just earned 5 points")
else:
    print("The player just earned 10 points.")
    
    
#   5.5
# alien_color = 'green'

# if alien_color == 'green':
#     print("The player earned 5 points.")
# elif alien_color == 'yellow':
#     print("The player earned 10 points.")
# else:
#     print("The player earned 15 points.")



alien_color = 'yellow'

if alien_color == 'green':
    print("The player earned 5 points.")
elif alien_color == 'yellow':
    print("The player earned 10 points.")
else:
    print("The player earned 15 points.")


alien_color = 'red'

if alien_color == 'green':
    print("The player earned 5 points.")
elif alien_color == 'yellow':
    print("The player earned 10 points.")
else:
    print("The player earned 15 points.")
    


age = 25

if age < 2:
    print("The person is a baby.")
elif age < 4:
    print("The person is a toddler.")
elif age < 13:
    print("The person is a kid.")
elif age < 20:
    print("The person is a teenager.")
elif age < 65:
    print("The person is an adult.")
else:
    print("The person is an elder.")


favorite_fruit = {"grapes","mangoes","udara"}

if "grapes" in favorite_fruit:
    print("You really like grapes!")
    
if "mangoes" in favorite_fruit:
    print("You really like mangoes!")
    
if "udara" in favorite_fruit:
    print("You really like udara!")

#page 177
usernames = {"Chidi","Onyi","Amara","admin","Rita"}
for i in usernames:
    if i == "admin":
        print("Hello admin, would you like to see a status report?")
    else:
        print(f"Hello {i}, thank you for logging in again!")
        
        
        
usernames = []


if usernames:
    for username in usernames:
        if username == "admin":
            print("Hello admin, would you like to see a status report?")
        else:
            print(f"Hello {username}, thank you for logging in again.")
else:
    print("We need to find some users!")



current_users = ["Obi", "Janet", "Amara", "Anthony", "David"]

new_users = ["obi", "Amara", "Janet", "Peter", "Jessica"]

current_users_lower = []

for user in current_users:
    current_users_lower.append(user.lower())

for new_user in new_users:
    if new_user.lower() in current_users_lower:
        print(f"{new_user} will need to enter a new username.")
    else:
        print(f"{new_user} is available.")




numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

for number in numbers:
    if number == 1:
        print("1st")
    elif number == 2:
        print("2nd")
    elif number == 3:
        print("3rd")
    else:
        print(f"{number}th")


#Page 228
topping = ""

while topping != "quit":
    topping = input("Enter a pizza topping: ")

    if topping != "quit":
        print(f"I'll add {topping} to your pizza.")
        
       
       
        
age = ""

while age != "quit":
    age = input("Enter your age or type 'quit' to exit: ")

    if age == "quit":
        break

    age = int(age)

    if age < 3:
        print("Your ticket is free.")
    elif age <= 12:
        print("Your ticket costs $10.")
    else:
        print("Your ticket costs $15.")
        
        
        
active = True

while active:
    topping = input("Enter a pizza topping: ")

    if topping == "quit":
        active = False
    else:
        print(f"I'll add {topping} to your pizza.")
        
        
        

number = 1
while number <= 5:
    print(number)

#page 233
sandwich_orders = ["tuna", "chicken", "pastrami", "egg"]

finished_sandwiches = []

while sandwich_orders:
    sandwich = sandwich_orders.pop()

    print(f"I made your {sandwich} sandwich.")

    finished_sandwiches.append(sandwich)

print("\nThe following sandwiches were made:")

for sandwich in finished_sandwiches:
    print(sandwich)
    
    
    
sandwich_orders = [
    "tuna",
    "pastrami",
    "chicken",
    "pastrami",
    "egg",
    "pastrami"
]

finished_sandwiches = []

print("The deli has run out of pastrami.")

while "pastrami" in sandwich_orders:
    sandwich_orders.remove("pastrami")

while sandwich_orders:
    sandwich = sandwich_orders.pop()

    print(f"I made your {sandwich} sandwich.")

    finished_sandwiches.append(sandwich)

print("\nThe following sandwiches were made:")

for sandwich in finished_sandwiches:
    print(sandwich)
    
    
    
  
  
responses = []

polling_active = True

while polling_active:
    name = input("What is your name? ")
    place = input("If you could visit one place in the world, where would you go? ")

    responses.append((name, place))

    another = input("Would you like another person to respond? (yes/no) ")

    if another.lower() == "no":
        polling_active = False

print("\n--- Dream Vacation Poll Results ---")

for name, place in responses:
    print(f"{name} would like to visit {place}.")



#Slack assignment on enumerations

nums = [2, 7, 11, 15]
target = 18

seen = {}

for i, num in enumerate(nums):
    complement = target - num

    if complement in seen:
        print([seen[complement], i])
        break

    seen[num] = i