import random
# -------------------------------------------- 
# Day 2 Challenges
# -------------------------------------------- 

x= 0
while x<21 :
    print(x)
    x= x+1

for x in range(21):
    print (x)


message = "Welcome to Day 2.\nToday we are learning about conditionals.\nLet's practice writing some conditionals of our own!"
print(message)
# -------------------------------------------- 

print("------------------- Challenge 1 -------------------")
# Can you drive?
   # Prompt the user to enter their age.
   # Write conditional statements that print out whether you can drive in your city. 
print("What is your age")
x=int(input())
if(x>17):
    print("You can drive")
elif(x>15):
    print("You can get a learners permit")
if(x<15):
    print("Can't drive :(")













# -------------------------------------------- 

print("------------------- Challenge 2 -------------------") 

# Who placed first?
   # Write conditional statements that checks which is the highest and prints the highest score. 
   # Hint: Create three variables and assign them random scores. 

person1= random.randint(0, 20)
person2= random.randint(0, 20)
person3= random.randint(0,20)

if(person1> person2) and (person1> person3):
    print("player 1 wins")
    print(person1)
elif ((person2> person1) and (person2> person3)):
    print("player 2 wins")
    print(person2)
elif((person3> person1) and (person3> person2)):
    print("player 3 wins")
    print(person3)
else :
    print("There has been a tie between players for top score")









# -------------------------------------------- 

print("------------------- Challenge 3 -------------------")

# One of the most common parts of our daily routine is checking the weather. 
# Our outfit and accessories are dependent on the temperature and conditions outside. 
# ie. We're probably not going to wear shorts out when it's snowing...


# **** Challenge 3: Part 1 ****
# Write a conditional statement that checks the value of the weather variable 
# and prints out a weather report based on the current weather:
# Rainy: Bring an umbrella
# Sunny: Wear a hat and sunglasses
# Snowing: Wear gloves and a scarf 

# Here's a variable to get you started:
weather = "rainy"
print("What is your weather : sunny, rainy, or snowing")
answer= input()
print("What is the weather:")
answer2= int(input())
if("rainy"==answer):
    print("Bring an umbrella")
elif("sunny"==answer):
    print("Wear a hat and sunglasses")
else:
    print("Wear gloves and a scarf ")
if(answer2>60):
    print("you should style it with something light")
else:
    print("wear something warmer")















# Tip: Try changing the value of the weather variable to test your other conditions.

# **** Challenge 3: Part 2 ****
# Now that you've written conditions for specific weather forecasts, let's also add in temperature! 
# You can't dress accordingly if you only know that it's raining outside but not how cold it is!
# For example:
    # If it's raining and 60 degrees, you might want to bring your umbrella and wear a light jacket.
    # However, if it's raining and 30 degrees, you might want to break out a warmer jacket with your umbrella instead. 
    
   # Add to your conditional statements above and modify your weather reports to also take into account the temperature. 
   # Make sure to account for at least three different temperatures!
   # Hint: You will need another variable to keep track of the temperature.













# -------------------------------------------- 

print("------------------- Challenge 4 -------------------")

# Prompt the user to enter the day of the week (1-7 representing Monday - Sunday)
# Write a set of conditionals that will take a number from 1 to 7 
# and print out the corresponding day of the week. 
# Make sure to add a statement that accounts for any numbers out of range! 

print("What day of the week are you in: Mon through Sun(1-7)")
answer3= int(input())
if(answer3>10):
    print("out of range")
elif answer3==1 :
    print("Mon")
elif answer3==2:
    print("Tues")
elif answer3==3:
    print("Weds")
elif answer3==4:
    print("Thurs")
elif answer3==5:
    print("Fri")
elif answer3==6:
    print("Sat")
elif answer3==7:
    print("Sun")



# -------------------------------------------- 

print("------------------- Challenge 5 -------------------")

# A leap year is a calendar year that contains an additional day added 
# to keep the calendar year synchronized with the astronomical year or seasonal year.
# To calculate if a specific year is/was a leap year, you can follow the following steps:
     # 1. If the year is evenly divisible by 4, go to step 2. Otherwise, go to step 5.
     # 2. If the year is evenly divisible by 100, go to step 3. Otherwise, go to step 4.
     # 3. If the year is evenly divisible by 400, go to step 4. Otherwise, go to step 5.
     # 4. The year is a leap year (it has 366 days).
     # 5. The year is not a leap year (it has 365 days).

# Those are a lot of conditions...
# Your challenge is to translate the steps above into conditionals which will evaluate if the 
# year stored in a variable is/was a leap year.






