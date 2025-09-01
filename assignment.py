
# ======================
# FUNCTIONS & SCOPE TASKS
# ======================

# 1
def task1_sum_of_two_numbers(a, b):
    """
    Task 1:
    Write a function that accepts two numbers (a and b) as parameters
    and returns their sum.
    Test the function by calling it with different numbers.
    """
    return a + b


# 2
def task2_square_number(n):
    """
    Task 2:
    Write a function that accepts a number and returns its square.
    Example: square_number(5) → 25
    """
    return n ** 2


# 3
def task3_greet_user(name):
    """
    Task 3:
    Write a function that accepts a person's name as a parameter
    and prints a greeting message like: "Hello, John!"
    """
    print(f"Hello, {name}!")


# 4
def task4_area_of_rectangle(length, width):
    """
    Task 4:
    Write a function that accepts the length and width of a rectangle
    and returns its area.
    Formula: area = length * width
    """
    area = length * width
    return area
    


# 5
def task5_perimeter_of_square(side):
    """
    Task 5:
    Write a function that accepts the side length of a square
    and returns its perimeter.
    Formula: perimeter = 4 * side
    """
    perimeter = 4 * side
    return perimeter


# 6
def task6_celsius_to_fahrenheit(celsius):
    """
    Task 6:
    Write a function that converts a temperature from Celsius to Fahrenheit.
    Formula: (celsius * 9/5) + 32
    """
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius} degree Celsius converted to Fahrenheit is {fahrenheit} fahrenheit")


# 7
def task7_find_max(a, b, c):
    """
    Task 7:
    Write a function that accepts three numbers as parameters
    and returns the largest number.
    """
    largest_number = 0
    if a > b and a > c:
	    largest_number = a
    elif b > a and b > c:
    	largest_number = b
    else:
	    largest_number = c
    return largest_number


# 8
def task8_even_or_odd(n):
    """
    Task 8:
    Write a function that accepts a number and returns
    "Even" if the number is even, and "Odd" if the number is odd.
    """
    if n % 2 == 0:
	    even = n
	    return f"{n} is Even"
    else:
	    odd = n
	    return f"{n} is Odd"


# 9
def task9_count_vowels(word):
    """
    Task 9:
    Write a function that accepts a word as a parameter
    and returns the number of vowels (a, e, i, o, u) in the word.
    Example: count_vowels("apple") → 2
    """
    number_of_vowels = 0
    vowels = ["a","e","i","o","u"]
    for character in word:
	    if character in vowels:
		    number_of_vowels += 1
    return number_of_vowels


# 10
def task10_multiply_list(numbers):
    """
    Task 10:
    Write a function that accepts a list of numbers as a parameter
    and returns the product of all the numbers in the list.
    Example: multiply_list([1, 2, 3, 4]) → 24
    """
    
    total = 1
    
    for number in numbers:
	    total *= number 
    return total


# 11
def task11_reverse_string(text):
    """
    Task 11:
    Write a function that accepts a string as a parameter
    and returns the string reversed.
    Example: reverse_string("hello") → "olleh"
    """
    reverse_string = text[::-1]
    return reverse_string


# 12
def task12_is_prime(n):
    """
    Task 12:
    Write a function that accepts a number as a parameter
    and returns True if the number is prime, otherwise False.
    """
    if n <= 1: return False
    for number in range(2,n):
	    if n % number == 0:
		    return False
    return f"{n} is True"

# 13

global_variable = "Global Variable"

def task13_scope_demo():
    """
    Task 13:
    Demonstrate local and global scope.
    Create a global variable, and then inside a function,
    create a local variable with the same name. Print both
    to show how local and global scope works.
    """
    local_variable = "Local Variable" 
    print(local_variable)   


# 14
def task14_sum_list(numbers):
    """
    Task 14:
    Write a function that accepts a list of numbers
    and returns the sum of all the elements in the list.
    Do not use Python's built-in sum() function.
    """
    total = 0
    for number in numbers:
	    total += number
    return total


# 15
def task15_average_of_list(numbers):
    """
    Task 15:
    Write a function that accepts a list of numbers
    and returns the average.
    Formula: average = sum of numbers / count of numbers
    """
    sum_of_numbers = 0
    for number in numbers:
	    sum_of_numbers += number
    
    count_of_numbers = len(numbers)
    average = sum_of_numbers // count_of_numbers
    return average


# 16
def task16_factorial(n):
    """
    Task 16:
    Write a function that accepts a number and returns its factorial
    using a loop (not recursion).
    Example: factorial(5) → 120
    """
    result = 1
    for i in range(1, n + 1):
	    result *= i
    return result


# 17
def task17_palindrome_check(word):
    """
    Task 17:
    Write a function that checks if a word is a palindrome.
    A palindrome reads the same forwards and backwards.
    Example: palindrome_check("madam") → True
    """
    return word == word[::-1] 


# 18
def task18_convert_minutes_to_hours(minutes):
    """
    Task 18:
    Write a function that accepts minutes as input
    and converts it into hours and minutes.
    Example: 130 minutes → "2 hour(s) 10 minute(s)"
    """
    hours = minutes // 60
    mins = minutes % 60
    print(f"{hours} hour(s) {mins} minutes(s)")


# 19
def task19_find_min(numbers):
    """
    Task 19:
    Write a function that accepts a list of numbers
    and returns the smallest number.
    Do not use Python's built-in min() function.
    """
    smallest = numbers[0]
    for number in numbers:
	    if number < smallest:
		    smallest = number
    return smallest


# 20
def task20_simple_interest(principal, rate, time):
    """
    Task 20:
    Write a function that calculates simple interest.
    Formula: (principal * rate * time) / 100
    """
    simple_interest = (principal * rate * time) / 100
    print(f"The simple interest of {principal} * {rate} * {time} is {simple_interest}")


# 21

def task21_calculator(a, b, operation):
    """
    Task 21:
    Write a function that works like a simple calculator.
    It should accept two numbers and an operation (+, -, *, /)
    and return the result.
    Example: calculator(4, 2, "+") → 6
    """
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero"
    else:
        return "Invalid Operation"


# 22
def task22_string_length(text):
    """
    Task 22:
    Write a function that accepts a string
    and returns its length without using len().
    """
    count = 0
    for character in text:
        count += 1
    return count

# 23
def task23_grade_student(score):
    """
    Task 23:
    Write a function that accepts a score (0–100)
    and returns the grade based on this scale:
    A: 70–100
    B: 60–69
    C: 50–59
    D: 40–49
    E: 30–39
    F: 0–29
    """
    if 70 <= score <= 100: return "A"
    elif 60 <= score <= 69: return "B"
    elif 50 <= score <= 59: return "C"
    elif 40 <= score <= 49: return "D"
    elif 30 <= score <= 39: return "E"
    elif 0 <= score <= 29: return "F"
    else: return "Invalid score"


# 24
def task24_swap_values(a, b):
    """
    Task 24:
    Write a function that accepts two values
    and returns them swapped.
    Example: swap_values(3, 7) → (7, 3)
    """
    return b,a


# 25
count = 0
#print(f"Default state of count is {count}")
def task25_scope_counter():
    """
    Task 25:
    Create a counter function that uses a global variable.
    Each time the function is called, it should increase
    the counter by 1 and print the current count.
    This demonstrates modifying global variables inside functions.
    """
    global count
    count += 1
    print(f"Increased state of count is {count}")


# ================================
# ADDITIONAL 25 FUNCTION TASKS
# ================================

# 26
def task26_calculate_bmi(weight, height):
    """
    Task 26:
    Write a function that accepts weight (kg) and height (m),
    and returns the Body Mass Index (BMI).
    Formula: BMI = weight / (height^2)
    Round the result to 2 decimal places.
    """
    return round(weight / (height ** 2), 2)


# 27
def task27_discounted_price(price, discount_percent):
    """
    Task 27:
    Write a function that accepts an item's price and discount percentage,
    and returns the final price after discount.
    Example: discounted_price(1000, 20) → 800
    """
    return price - (price * discount_percent / 100)


# 28
def task28_movie_ticket_price(age):
    """
    Task 28:
    Write a function that determines ticket price based on age:
    - Age < 12: 500
    - 12 <= Age < 18: 700
    - 18 <= Age < 60: 1000
    - Age >= 60: 600
    Return the ticket price.
    """
    if age < 12:
        return 500
    elif age < 18:
        return 700
    elif age < 60:
        return 1000
    else:
        return 600


# 29
def task29_shopping_total(prices):
    """
    Task 29:
    Write a function that accepts a list of item prices
    and returns the total cost of all items.
    """
    total = 0
    for price in prices:
        total += price
    return total


# 30
def task30_convert_to_seconds(hours, minutes, seconds):
    """
    Task 30:
    Write a function that accepts hours, minutes, and seconds
    and converts the entire time to total seconds.
    Example: 1h 1m 1s → 3661 seconds
    """
    return hours * 3600 + minutes * 60 + seconds


# 31
def task31_find_median(numbers):
    """
    Task 31:
    Write a function that accepts a list of numbers
    and returns the median value.
    (Hint: Sort the list first, then handle odd/even length cases.)
    """
    numbers.sort()
    lenght = len(numbers)
    median = lenght // 2

    if lenght % 2 == 1:
	    return numbers[median]
    else:
	    return (numbers[median - 1] + numbers[median]) / 2


# 32
def task32_parking_fee(hours):
    """
    Task 32:
    Write a function that calculates parking fees:
    - First 2 hours: 200 Naira flat
    - Every additional hour: 100 Naira
    Example: parking_fee(5) → 200 + 3*100 = 500
    """
    if hours == 2:
	    print(f"Parking fee for {hours}h is 200")
    else:
	    fee = 200 + (hours - 2) * 100
	    print(f"Parking fee for {hours}h is {fee}")


# 33
def task33_word_count(sentence):
    """
    Task 33:
    Write a function that accepts a sentence
    and returns the number of words in it.
    Example: "I love Python" → 3
    """
    return len(sentence.split())


# 34
def task34_capitalize_names(names):
    """
    Task 34:
    Write a function that accepts a list of names in lowercase
    and returns a new list with each name capitalized.
    Example: ["john", "mary"] → ["John", "Mary"]
    """
    for name in range(len(names)):
	    names[name] = names[name].capitalize()
    return names


# 35
def task35_student_pass_fail(score):
    """
    Task 35:
    Write a function that accepts a student's score
    and returns "Pass" if score >= 50, otherwise "Fail".
    """
    if score >= 50:
	    return "Pass"
    else:
	    return "Fail"


# 36
def task36_calculate_fine(days_late):
    """
    Task 36:
    Write a function that calculates library book fine:
    - First 5 days: 20 per day
    - 6–10 days: 50 per day
    - Beyond 10 days: 100 per day
    Example: calculate_fine(7) → 5*20 + 2*50 = 200
    """
    
    if days_late <= 5:   
        fine = days_late * 20
    elif days_late <= 10:
        fine = (5 * 20) + ((days_late - 5) * 50)
    else:
        fine = (5 * 20) + (5 * 50) + ((days_late - 10) * 100)
    
    print(f"Fine for {days_late} days late is {fine}")





# 37
def task37_convert_currency(amount, rate):
    """
    Task 37:
    Write a function that converts money from one currency to another
    using a given conversion rate.
    Example: convert_currency(100, 1500) → 150000
    """
    
    convert = amount * rate
    print(f"Coversion of {amount} with rate being {rate} is {convert}")
    
    

# 38
def task38_gas_station_bill(liters, price_per_liter):
    """
    Task 38:
    Write a function that accepts the number of liters purchased
    and the price per liter, then returns the total cost.
    """
    
    total_cost = liters * price_per_liter
    print(f"Total cost of {liters} liter/liters with price per liter being {price_per_liter} is {total_cost}")
    
    

# 39
def task39_is_leap_year(year):
    """
    Task 39:
    Write a function that accepts a year and returns True if it is a leap year,
    otherwise False.
    Rule: Year divisible by 4 → leap year, but divisible by 100 → not leap,
    unless divisible by 400.
    """
    
    if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
	    return True
    else:
	    return False
    
# 40
def task40_password_strength(password):
    """
    Task 40:
    Write a function that checks password strength:
    - Length >= 8
    - Contains at least one digit
    - Contains at least one uppercase letter
    Return "Strong" if all conditions are met, otherwise "Weak".
    """
    
    has_digit = any(char.isdigit() for char in password)
    has_upper = any(char.isupper() for char in password)
    
    if len(password) >= 8 and has_digit and has_upper:
        return "Strong"
    else:
        return "Weak"

    
# 41
def task41_shirt_order(quantity, price_per_shirt, discount_threshold=10, discount_rate=0.1):
    """
    Task 41:
    Write a function to calculate the total price of a shirt order.
    - If quantity >= discount_threshold, apply discount_rate.
    Example: shirt_order(12, 2000) → discounted price
    """
    if quantity >= discount_threshold:
	    total = price_per_shirt * quantity
	    discounted_price = total * discount_rate
	    price_after_discount = total - discounted_price
	    print(f'''
	    	       Quantity: {quantity} shirts 
	    	       Price Per One: {price_per_shirt}
		       Supposed Payment: {total}
		       Discounted Price: {discounted_price}
		       Payment After Discount: {price_after_discount}
		       ''')
    else:
   	 print("No discount")


# 42
def task42_find_mode(numbers):
    """
    Task 42:
    Write a function that finds the mode (most frequent number) in a list.
    If there are multiple modes, return any one of them.
    """
    frequent = {}
    for number in numbers:
	    if number in frequent:
		    frequent[number] += 1
	    else:
		    frequent[number] = 1
    most_frequent = None
    count = 0
    for number, value in frequent.items():
	    if value > count:
		    most_frequent = number
		    count = value
    return most_frequent


# 43
def task43_student_average(scores):
    """
    Task 43:
    Write a function that accepts a dictionary of subject:score
    and returns the student's average score.
    Example: {"math": 80, "english": 70} → 75.0
    """
    subjects = len(scores)
    total = sum(scores.values())
    average_score = total / subjects
    return average_score
    


# 44
def task44_calculate_age(current_year, birth_year):
    """
    Task 44:
    Write a function that accepts current year and birth year,
    and returns the age.
    Example: calculate_age(2025, 2000) → 25
    """
    age = current_year - birth_year
    return age


# 45
def task45_salary_after_tax(salary, tax_rate=0.15):
    """
    Task 45:
    Write a function that calculates net salary after deducting tax.
    Example: salary_after_tax(100000) → 85000
    """
    salary -= salary * tax_rate
    print(salary)


# 46
def task46_water_bill(units):
    """
    Task 46:
    Write a function to calculate water bill based on units:
    - First 30 units → 50 per unit
    - Next 20 units → 75 per unit
    - Beyond 50 units → 100 per unit
    """
    if units <= 30:
        total_bill = units * 50
    elif units <= 50:
        total_bill = (30 * 50) + ((units - 30) * 75)
    else:
        total_bill = (30 * 50) + (20 * 75) + ((units - 50) * 100)
    
    return total_bill


# 47
def task47_find_longest_word(sentence):
    """
    Task 47:
    Write a function that accepts a sentence
    and returns the longest word in it.
    Example: "I love programming" → "programming"
    """
    words = sentence.split()
    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest


# 48
def task48_banking_withdraw(balance, withdraw_amount):
    """
    Task 48:
    Write a function to simulate ATM withdrawal.
    - If withdraw_amount <= balance, return new balance
    - Otherwise return "Insufficient funds"
    """
    if withdraw_amount <= balance:
        return balance - withdraw_amount
    else:
        return "Insufficient funds"



# 49
def task49_calculate_grade_point(score):
    """
    Task 49:
    Write a function that converts score (0–100) into grade points:
    - 70–100 → 5
    - 60–69 → 4
    - 50–59 → 3
    - 45–49 → 2
    - 40–44 → 1
    - <40 → 0
    """
    if 70 <= score <= 100:
        return 5
    elif 60 <= score <= 69:
        return 4
    elif 50 <= score <= 59:
        return 3
    elif 45 <= score <= 49:
        return 2
    elif 40 <= score <= 44:
        return 1
    else:
        return 0


# 50
def task50_weather_advice(temperature, raining):
    """
    Task 50:
    Write a function that gives advice based on weather:
    - If raining → "Take an umbrella"
    - Else if temperature > 30 → "Wear light clothes"
    - Else if temperature < 15 → "Wear a jacket"
    - Else → "Weather is fine"
    """
    if raining:
        return "Take an umbrella"
    elif temperature > 30:
        return "Wear light clothes"
    elif temperature < 15:
        return "Wear a jacket"
    else:
        return "Weather is fine"




# Task 1

a = int(input("enter a number: "))
b = int(input("enter a number: "))
total = task1_sum_of_two_numbers(a, b)
print(f"Total of {a} + {b} = {total}")

# Task 2

n = int(input("enter a number: "))
square = task2_square_number(n)
print(f"The square of {n} is {square}")

# Task 3

name = input("enter you name: ")
task3_greet_user(name)

# Task 4

length = float(input("enter lenght: "))
width = float(input("enter breadth: "))
area = task4_area_of_rectangle(length, width)
print(f"Length of {length} and Width of {width} is {area}")

# Task 5

side = float(input("enter the side length of a square to get the perimeter: "))
perimeter = task5_perimeter_of_square(side)
print(f"The Perimeter of the side lenght of {side} of a square is {perimeter}")

# Task 6

celsius = int(input("enter celsius: "))
task6_celsius_to_fahrenheit(celsius)

# Task 7

a = int(input("enter first number: "))
b = int(input("enter second number: "))
c = int(input("enter third number: "))

largest_number = task7_find_max(a, b, c)
print(f"Laregest number between {a}, {b}, {c} is {largest_number} ")

# Task 8

n = int(input("enter a number: "))
even_or_odd =  task8_even_or_odd(n)
print(even_or_odd)

# Task 9

word = input("enter a word: ")
number_of_vowels =  task9_count_vowels(word)
print(f"Number of vowels in word is {number_of_vowels}")

# Task 10

numbers = [1, 2, 3, 4]
total = task10_multiply_list(numbers)
print(f"Product of {numbers} is {total}")

# Task 11

text = input("enter a text: ")
reverse_string = task11_reverse_string(text)
print(f"Reverse of {text} is: {reverse_string}")

# Task 12

n = int(input("enter a number: "))
prime = task12_is_prime(n)
print(prime)

# Task 13

print(global_variable)
task13_scope_demo()

# Task 14

numbers = [4, 7, 1, 6, 5]
result =  task14_sum_list(numbers)
print(f"Result of the Sum of the numbers in {numbers} is {result}")

# Task 15

numbers = [8, 3, 4, 1, 9]
result =  task15_average_of_list(numbers)
print(f"The average from {numbers} is {result}")

# Task 16

n = int(input("enter a number: "))
result =  task16_factorial(n)
print(f"Factorial of {n} is {result}")

# Task 17

word = input("enter a word: ")
result =  task17_palindrome_check(word)
print(result)

# Task 18

minutes = int(input("enter minutes: "))
task18_convert_minutes_to_hours(minutes)

# Task 19

numbers = [3, 2, 7, 1, 6]
result =  task19_find_min(numbers)
print(f"The smallest number in {numbers} is {result}")

# Task 20
principal = int(input("enter principal: "))
rate = int(input("enter rate: "))
time = float(input("enter time: "))
task20_simple_interest(principal, rate, time)

# Task 21

a = int(input("enter first number: "))
b = int(input("enter second number: "))
operation = input("enter operation: ")
result = task21_calculator(a, b, operation)
print(result)

# Task 22

text = input("enter word: ")
result = task22_string_length(text)
print(f"Lenght of {text} is {result}")

# Task 23

score = float(input("enter score: "))
result = task23_grade_student(score)
print(result)

# Task 24

a = int(input("enter first number: "))
b = int(input("enter second number: "))
result = task24_swap_values(a, b)
print(result)

# Task 25

task25_scope_counter()

# Task 26

weight = int(input("enter weight: "))
height = float(input("enter height: "))
result = task26_calculate_bmi(weight, height)
print(f"Body Mass Index(BMI) is: {result}")


# Task 27

price = float(input("enter price: "))
discount_percent = int(input("enter discount percent: "))
result = task27_discounted_price(price, discount_percent)
print(f"Final price after discount is: {result}")


# Task 28

age = int(input("enter age: "))
result = task28_movie_ticket_price(age)
print(f"Ticket price for age {age} is: {result}")

# Task 29

prices = [1200.0, 500.0, 4000.0, 2000.0]
result = task29_shopping_total(prices)
print(f"Total price of items in {prices} is: {result}")

hours = int(input("enter hour: "))
minutes = int(input("enter minutes: "))
seconds = int(input("enter seconds: "))
result = task30_convert_to_seconds(hours, minutes, seconds)
print(f"{hours}h {minutes}m {seconds}s == {result}")

# Task 31

numbers = [3, 5, 6, 9, 2]
result = task31_find_median(numbers)
print(f"The median value of {numbers} is: {result}")

# Task 32

hours = int(input("enter hours: "))
task32_parking_fee(hours)


# Task 33

sentence = input("enter sentence: ")
result = task33_word_count(sentence)
print(f"Number of words in {sentence} is {result}")


# Task 34

names = ["john","mary","onfi"]
print(names)
result = task34_capitalize_names(names)
print(f"The Captitalization version is: {result}")


# Task 35

score = int(input("enter score: "))
result = task35_student_pass_fail(score)
print(result)

# Task 36

days_late = int(input("enter days late: "))
task36_calculate_fine(days_late)

# Task 37

amount = float(input("enter amount: "))
rate = float(input("enter rate: "))
task37_convert_currency(amount, rate)

# Task 38

liters = int(input("enter number of liters: "))
price_per_liter = float(input("enter price per liter: "))
task38_gas_station_bill(liters, price_per_liter)

# Task 39

year = int(input("enter year: "))
result = task39_is_leap_year(year)
print(result)

# Task 40

password = input("enter password: ")
result = task40_password_strength(password)
print(result)

# Task 41


quantity = int(input("enter quantity of shirts: "))
price_per_shirt = float(input("enter price per shirt: "))

task41_shirt_order(quantity, price_per_shirt, discount_threshold=10, discount_rate=0.1)

# Task 42

numbers = [2, 5, 2,5,4,5, 7, 2, 5]
result = task42_find_mode(numbers)
print(result)

# Task 43


result = task43_student_average({"math": 80, "english": 70})
print(result)

# Task 44

current_year = int(input("enter current year: "))
birth_year = int(input("enter birth year: "))
result = task44_calculate_age(current_year, birth_year)
print(result)

# Task 45

salary = float(input("enter salary: "))
task45_salary_after_tax(salary, tax_rate = 0.15)

# Task 46

units = int(input("enter units: "))
result = task46_water_bill(units)
print(result)

# Task 47

sentence = input("enter a sentence: ")
result = task47_find_longest_word(sentence)
print(result)

# Task 48

balance = float(input("enter balance: "))
withdraw_amount = float(input("enter withdraw amount: "))
result = task48_banking_withdraw(balance, withdraw_amount)
print(result)

# Task 49

score = int(input("enter score: "))
result = task49_calculate_grade_point(score)
print(result)

# Task 50

temperature = int(input("enter temperature: "))
raining = True
result = task50_weather_advice(temperature, raining)
print(result)
