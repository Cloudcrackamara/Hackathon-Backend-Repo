# Exercise 1 

instructor_name ="Alex"
number_of_students ="30"
course_name = "Python class"

print(f"Instructor: {instructor_name}, Students: {number_of_students}, Course: {course_name}")
#=====================================================================================

# ### Exercise 2 

students_morning = 15
students_evening = 25

print(f"Before Swap: Morning Batch = {students_morning}, Evening Batch = {students_evening}")

students_morning, students_evening = students_evening, students_morning

print(f"After Swap: Morning Batch = {students_morning}, Evening Batch = {students_evening}")
#=====================================================================================

# ### Exercise 3 
python_students, java_students, ai_students = 25, 18, 12

print(f"Python = {python_students}, Java = {java_students}, AI = {ai_students}")



# ### Exercise 4 ==================================================================
age = 21
course_rating = 4.9
course_name = "Python Programming"

print(f"{age} is of type {type(age)}")
print(f"{course_rating} is of type {type(course_rating)}")
print(f"{course_name} is of type {type(course_name)}")


# ### Exercise 5 ==================================================================

instructor = "The instructor"
academy_name = "Lkhibra Academy"
slogan = "Learning Python is fun!"

output = instructor + " at " + academy_name + ' says: "' + slogan + '"'

print(output)
#=================================================================================

## Part B — Data Types & Conversions

# ### Exercise 6 ==============================================================


integer_value = int("100")

string_value = str(42)

print(f"Integer value: {integer_value}, Type: {type(integer_value)}")
print(f"String value: {string_value}, Type: {type(string_value)}")

### Exercise 7 ============================================================

float_to_int = int(9.75)
int_to_float = float(50)

print(f"Float to Int: {float_to_int}, Type: {type(float_to_int)}")
print(f"Int to Float: {int_to_float}, Type: {type(int_to_float)}")

# ## Exercise 8 =================================================================

true = int(True)
false = int(False)


print(f"True as an integer: {true}")
print(f"False as an integer: {false}")


# ### Exercise 9 ================================================================

words = ["Python", "is", "amazing"]
string_value = ", ".join(words)
list_value = string_value.split(", ")


print(f"List to String: {string_value}")
print(f"String to List: {list_value}")


# ### Exercise 10 =================================================================

academy = {
    "name": "Lkhibra Academy",
    "age": 5,
    "language": "Python"
}

keys = list(academy.keys())
values = list(academy.values())

print(f"Keys: {keys}")
print(f"Values: {values}")

## Part C — Operators & Expressions

### Exercise 11 ===================================================================``
 
a = 10
b = 5


addition = a + b
subtraction = a - b
multiplication = a * b
division = a / b
modulus = a % b

print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")
print(f"Division: {division}")
print(f"Modulus: {modulus}")

# ### Exercise 12 ==================================================================

a = 10
b = 5


print(f"10 > 5: {a > b}")
print(f"10 < 5: {a < b}")
print(f"10 == 10: {a == 10}")
print(f"10 != 5: {a != b}")
print(f"10 >= 5: {a >= b}")
print(f"10 <= 5: {a <= b}")

# ### Exercise 13===================================================================

print(f"True and False: {True and False}")
print(f"True or False: {True or False}")
print(f"Not True: {not True}")

# ### Exercise 14====================================================================
number = 10
print(f"Initial Value: {number}")

number += 5
print(f"After += : {number}")


number -= 3
print(f"After -= : {number}")

number *= 2
print(f"After *= : {number}")

number /= 3
print(f"After /= : {number}")


number %= 8
print(f"After %= : {number}")

# ### Exercise 15 

a = 5
b = 3

print(f"5 & 3 = {a & b}")
print(f"5 | 3 = {a | b}")
print(f"5 ^ 3 = {a ^ b}")
print(f"5 << 1 = {a << 1}")
print(f"5 >> 1 = {a >> 1}")

## Part D — Conditionals

### Exercise 16 

number = int(input("Enter a number: "))


if number % 2 == 0:
    print(f"{number} is an even number.")
else:
    print(f"{number} is an odd number.")

### Exercise 17 

a, b, c = map(int, input("Enter three numbers: ").split())


if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print(f"The largest number is {largest}.")


# ### Exercise 18 

year = int(input("Enter a year: "))


if year % 400 == 0:
    print(f"{year} is a leap year.")
elif year % 100 == 0:
    print(f"{year} is not a leap year.")
elif year % 4 == 0:
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")


# # Exercise 19

score = int(input("Enter your score: "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {score} -> Grade: {grade}")

# Part E — String Operations & Formatting

# # Exercise 20

email = input("Enter an email address: ")
domain = email.split("@")[1]
print(f"Domain: {domain}")


# # # Exercise 21

review = input("Enter a review: ")
word_count = review.count("quality")
print(f"The word 'quality' appears {word_count} times.")


# Exercise 22

titles = ("Item", "Price")
item1 = ("Laptop", 1200.99)
item2 = ("Mouse", 25.50)

COL_WIDTH = 12

print(f"{titles[0].ljust(COL_WIDTH)}{titles[1].rjust(8)}")
print("-" * (COL_WIDTH + 8))

print(f"{item1[0].ljust(COL_WIDTH)}${item1[1]:>7.2f}")
print(f"{item2[0].ljust(COL_WIDTH)}${item2[1]:>.2f}")


# Exercise 23

sentence = "Lkhibra Academy is great"
words = sentence.split()
reversed_words = words[::-1]
output_sentence = " ".join(reversed_words)

print(output_sentence)


# Exercise 24

post = "Loving #Python and #Coding at #LkhibraAcademy"
words = post.split()

hashtags = []
for word in words:
    if word.startswith("#"):
        hashtags.append(word)

# hashtags = [word for word in words if word.startswith("#")]
print(f"Hashtags: {hashtags}")


# Exercise 25

password = input("Enter a password to validate: ")

has_min_length = len(password) >= 8
has_number = False
has_special = False
has_uppercase = False

special_characters = "!@#$%^&*(),.?\":{}|<>"

for char in password:
    if char.isdigit():
        has_number = True
    if char.isupper():
        has_uppercase = True
    if char in special_characters:
        has_special = True

if has_min_length and has_number and has_special and has_uppercase:
    print("Password Strength: Strong (Valid)")
else:
    print("Password Strength: Weak (Invalid)")

    if not has_min_length:
        print("- Must be at least 8 characters long.")
    if not has_uppercase:
        print("- Must include at least one uppercase letter.")
    if not has_number:
        print("- Must include at least one number.")
    if not has_special:
        print("- Must include at least one special character.")



# Exercise 26

messy_text = "   Hello   World  !   "

words = messy_text.split()

cleaned_text = " ".join(words)
print(f"Cleaned Text: '{cleaned_text.replace(" !", "!")}'")



# Exercise 27

sentence = "lkhibra academy python training"
sentence = sentence.title()
print(sentence)


# Exercise 28

text = "I love Python programming"
text = text.replace("Python", "Java")
print(text)


# Exercise 29

filename = input("Enter a filename: ")
if filename.startswith("report") and filename.endswith(".pdf"):
    print("This is a valid report PDF file.")
else:
    print("This is not a valid report PDF file.")


# Mini Project — Palindrome Checker
original_text = input("Enter a word or phrase: ")

cleaned_text = original_text.lower().replace(" ", "")
reversed_text = cleaned_text[::-1]
print(f"Cleaned Text: {cleaned_text}")

if cleaned_text == reversed_text:
    print(f"{original_text} is a palindrome!")
else:
    print(f"{original_text} is not a palindrome.")