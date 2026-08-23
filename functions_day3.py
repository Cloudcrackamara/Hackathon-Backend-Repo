# 8-3
def make_shirt(size,text):
    print(f"T-shirt size {size},T-shirt messag {text}")
    
make_shirt("XXL","Breath fresh air")
make_shirt("size=XL","text=Smile")

# 8-4
def make_shirt(size=  "Large", message= "I love Python"):
 print(f"I wear {size} and {message}")

make_shirt("Medium")
make_shirt("Small",message="Coding is fun")

8-5
def describe_city(city,country= "Iceland"):
    print(f"{city} is in {country}")
describe_city("Reykjavik ")
describe_city("Toronto","Canada")
describe_city("Enugu","Nigeria")



# #page 255

def city_country(city, country):

    output = f"{city}, {country}"

    return output


print(city_country("Paris", "France"))
print(city_country("Tokyo", "Japan"))
print(city_country("Lagos", "Nigeria"))

#8-7
def make_album(artist_name,album_title,number_of_songs=None):
    music_album ={"artist":artist_name,"title":album_title}
    if number_of_songs is not None:
            music_album["number_of_songs"] = number_of_songs
    return music_album

print(make_album("Dusin","Open Heaven",17))
print(make_album("Elthon John","Sacrifice"))
print(make_album("Davido","Aye"))

#8.8
def make_album(artist_name,album_title,number_of_songs=None):
    music_album ={"artist":artist_name,"title":album_title}
    if number_of_songs is not None:
            music_album["number_of_songs"] = number_of_songs
    return music_album
while True:
    print("\nArtist and Album")
    print("(enter 'q' to quit)")
    
    make_album =input("\nartist_name")
    if make_album == 'q':
        break
    make_album = input("\nalbum_title")
    if make_album == 'q':
        break



#page 261
messages = [
    "Hello, how are you?",
    "Have a great day!",
    "Keep learning Python!",
    "Are you there?"
]
def show_messages(messages):
    for message in messages:
        print(message)


show_messages(messages)

#
def sandwich(*sandwich_toppings):
    print(f"Total of {sandwich_toppings}that is being ordered")
    
sandwich("cucumber","cabbage")    
sandwich("Tomatoes","Ketchup","Egg")
sandwich("Extra bread","Peanut butter","Onion")

# 8-13

def build_profile(first, last, **user_info): 
    """Build a dictionary containing everything we know about 
a user.""" 
    user_info['first_name'] = first 
    user_info['last_name'] = last 
    return user_info 
user_profile = build_profile (
     "Amara",
     "Ekwebelem",
     age = 25,
     profession="Full Stack Engineer",
     home_address="Lagos",
     favorite_food="Rice"
    
     
     )
print(user_profile)

#8-14
def make_car(manufacturer,model_name,**others):
    return{"manufacturer":manufacturer,
           "model_name":model_name, 
           **others}
car = make_car(
        "subaru",
        "outback",
        color = "blue",
        tow_package ="True"
        
    )

print(car)


#10-6
try:
    number1 = int(input("Enter the first number: "))
    number2 = int(input("Enter the second number: "))

    result = number1 + number2

    print(f"The sum is: {result}")

except ValueError:
    print("Please enter numbers only.")
    
    
#10-7
while True:
    try:
        number1 = int(input("Enter the first number: "))
        number2 = int(input("Enter the second number: "))
    except ValueError:
        print("Please enter numbers only.")
        continue

    answer = number1 + number2
    print(f"The answer is {answer}")

    again = input("Would you like to add more numbers? (yes/no): ")

    if again == "no":
        break



# 10-8
try:
    with open("cats.txt") as file:
        print("Cats:")
        print(file.read())

    with open("dogs.txt") as file:
        print("Dogs:")
        print(file.read())

except FileNotFoundError:
    print("Sorry, one of the files could not be found.")

# 10-9
filenames = ['cats.txt', 'dogs.txt']

for filename in filenames:
    try:
        with open(filename) as file:
            contents = file.read()
    except FileNotFoundError:
        pass
    else:
        print(f"Contents of {filename}:")
        print(contents)

#10-10
from urllib.request import Request, urlopen

urls = [
    'https://www.gutenberg.org/cache/epub/11/pg11.txt',      # Alice's Adventures in Wonderland
    'https://www.gutenberg.org/cache/epub/42671/pg42671.txt' # Pride and Prejudice
]

for url in urls:
    try:
        request = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urlopen(request) as response:
            contents = response.read().decode('utf-8')
    except Exception as e:
        print(f"Sorry, could not access the file at {url}.")
        print(f"Error: {e}")
    else:
        contents_lower = contents.lower()

        approx_count = contents_lower.count('the')
        tighter_count = contents_lower.count('the ')

        print(f"--- {url} ---")
        print(f"Approximate count of 'the': {approx_count}")
        print(f"Tighter count of 'the ' (with space): {tighter_count}")
        print()



#PAGE 192
#6-1
person = {
    'first_name': 'Amarachi',
    'last_name': 'Ekwebelem',
    'age': 15,
    'city': 'Lagos State',
}

print(f"First name: {person['first_name']}")
print(f"Last name: {person['last_name']}")
print(f"Age: {person['age']}")
print(f"City: {person['city']}")

# 6-2
favorite_numbers = {
	'jane' : 27,
    'rita' : 28,
    'amara' : 28,
    'chidinma' : 33,
    'stanley' : 21,
}

for i, (name, number) in enumerate (favorite_numbers.items()):
    print(f"{1+i}: {name.title()}'s favorite number is {number}.\n")

# 6-3
glossary = {
    'variable': 'A name that refers to a value stored in memory.',
    'function': 'A named block of reusable code that performs a specific task.',
    'list': 'An ordered, changeable collection of items enclosed in square brackets.',
    'dictionary': 'A collection of key-value pairs enclosed in curly braces.',
    'loop': 'A structure that repeats a block of code multiple times.',
}

print(f"-- Variable: {glossary['variable']}\n")
print(f"-- Function: {glossary['function']}\n")
print(f"-- List: {glossary['list']}\n")
print(f"-- Dictionary: {glossary['dictionary']}\n")
print(f"-- Loop: {glossary['loop']}\n")

# ====================================================================================================================

# PAGE 201

# 6-4
glossary = {
    'variable': 'A name that refers to a value stored in memory.',
    'function': 'A named block of reusable code that performs a specific task.',
    'list': 'An ordered, changeable collection of items enclosed in square brackets.',
    'dictionary': 'A collection of key-value pairs enclosed in curly braces.',
    'loop': 'A structure that repeats a block of code multiple times.',
      'string': 'A sequence of characters enclosed in quotes, used to represent text.',
    'boolean': 'A data type that holds either True or False.',
    'parameter': 'A variable listed inside the parentheses in a function definition.',
    'argument': 'A value passed into a function when it is called.',
    'index': 'The numbered position of an item in a list or string, starting at 0.'
}

for i, (word, meaning) in enumerate (glossary.items()):
    print(f"{1+i}: {word.title()}: {meaning}\n")

# 6-5
rivers = {
    'nile': 'egypt',
    'amazon': 'brazil',
    'yangtze': 'china',
}

for i, (river, country) in enumerate (rivers.items()):
    print(f"{1+i}: The {river.title()} runs through {country.title()}.\n")

print()

for i, river in enumerate (rivers.keys()):
    print(f"{1+i}: {river.title()}")

print()

for i, country in enumerate (rivers.values()):
    print(f"{1+i}: {country.title()}")

# # 6-6
favorite_languages = {
    'jennifer': 'python',
    'chinwe': 'c++',
    'rita': 'typescript',
    'bona': 'ruby',
    'amara': 'python',
}

people_to_poll = ['jennifer', 'chinwe', 'rita', 'bona', 'amara', 'abigail']

for i, person in enumerate(people_to_poll):
    if person in (favorite_languages.keys()):
        print(f"{1+i}: Thank you, {person.title()}, for taking the poll.")
    else:
        print(f"{person.title()}, please take our poll!")

# ===================================================================================================================

# PAGE 210
# 6-7
person_1 = {
    'first_name': 'Amarachi',
    'last_name': 'Ekwebelem',
    'age': 15,
    'city': 'Lagos State',
}

person_2 = {
    'first_name': 'Rita',
    'last_name': 'Okafor',
    'age': 34,
    'city': 'Imo',
}

person_3 = {
    'first_name': 'Tomi',
    'last_name': 'Bello',
    'age': 38,
    'city': 'Abuja',
}

people = [person_1, person_2, person_3]

for person in people:
    print(f"--First name: {person['first_name']}")
    print(f"--Last name: {person['last_name']}")
    print(f"--Age: {person['age']}")
    print(f"--City: {person['city']}\n")

6-8
pet_1 = {
    'animal_type': 'dog',
    'owner': 'Chidinma',
}

pet_2 = {
    'animal_type': 'cat',
    'owner': 'Emeka',
}

pet_3 = {
    'animal_type': 'parrot',
    'owner': 'Bisi',
}

pet_4 = {
    'animal_type': 'rabbit',
    'owner': 'Ifeanyi',
}

pet_5 = {
    'animal_type': 'goldfish',
    'owner': 'Ngozi',
}

pets = [pet_1, pet_2, pet_3, pet_4, pet_5]

for pet in pets:
    print(f"Animal type: {pet['animal_type'].title()}")
    print(f"Owner: {pet['owner']}\n")

# 6-9
favorite_places = {
    'chidinma': ['Paris', 'Tokyo', 'Cape Town'],
    'amara': ['Lagos', 'Dubai', 'Canada'],
    'tomi': ['London', 'Accra', 'Nairobi'],
}

for name, places in favorite_places.items():
    print(f"\n{name.title()}'s favorite places are:")
    for i, place in enumerate (places):
        print(f"\t{1+i}: {place}")

# 6-10
favorite_numbers = {
	'amara': [27, 45],
    'rita': [28, 32],
    'claire': [28, 34],
    'chidinma': [33, 54],
    'segun': [21, 31],
}

for i, (name, number) in enumerate (favorite_numbers.items()):
    print(f"{1+i}: {name.title()}'s favorite numbers are: {number}.\n")

6-11
cities = {
    'lagos': {
        'country': 'nigeria',
        'population': 21000000,
        'fact': 'It is the largest city in Africa by population.',
    },
    'tokyo': {
        'country': 'japan',
        'population': 14000000,
        'fact': 'It is the most populous metropolitan area in the world.',
    },
    'cairo': {
        'country': 'egypt',
        'population': 10000000,
        'fact': 'It sits near the ancient Giza pyramid complex.',
    },
}

for city, city_info in cities.items():
    print(f"\n--City: {city.title()}")
    country = city_info['country']
    population = city_info['population']
    fact = city_info['fact']

    print(f"\tCountry: {country.title()}")
    print(f"\tPopulation: {population:,}")
    print(f"\tFact: {fact}")

# 6-12
users = {
    'aeinstein': {
        'first': 'albert',
        'last': 'einstein',
        'location': 'princeton',
    },
    'mcurie': {
        'first': 'marie',
        'last': 'curie',
        'location': 'paris',
    },
}

def add_user(users, username, **kwargs):
    """Add a new user to the users dictionary using keyword arguments."""
    users[username] = kwargs

add_user(users, 'cneche', first='neche', last='chukwu', location='enugu state')
add_user(users, 'cbishop', first='bishop', last='chukwu', location='rivers state')


for username, user_info in users.items():
    print(f"\nUsername: {username}")
    full_name = f"{user_info['first']} {user_info['last']}"
    location = user_info['location']
    print(f"\tFull name: {full_name.title()}")
    print(f"\tLocation: {location.title()}")
    