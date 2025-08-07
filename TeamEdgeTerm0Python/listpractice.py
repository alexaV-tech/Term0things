cars = ["Benz", "RollsRoyce", "Toyota", "Ferrari", "BMW"]
print(cars)
cars.remove("BMW")
print(cars)
cars.append("Honda") # adds at the end
print(cars)
cars.insert(2, "Mercades")#first where then what to insert
print(cars)
cars.clear #clears it all dosen't need a given
print(cars)
cars[3]= "Mazzarani" # replaces 




message= "he1Lo wOrLd!"
print(message.title())
message = message.lower()
message = message.replace("h", "H")
message = message.replace("w", "W")
message = message.replace("1", "l")
message = message.replace("0", "o")
print(message)

#strip() # cleans up any trailing but not spaces in the middle

greeting = "Hello!"
greeting = greeting.replace("!", "")
print(greeting)