class Car:
    def __init__(self, color):
        self.color = color
        self.is_on = False

    # Turn car on
    def turn_on(self):
        self.is_on = True
        print("Car is now ON")

    # Turn car off
    def turn_off(self):
        self.is_on = False
        print("Car is now OFF")

    # Move the car
    def move(self):
        if self.is_on:
            print(f"The {self.color} car is moving ")
        else:
            print("Turn on the car first!")

# Car color 
my_car = Car("Red")

print("Car color:", my_car.color)

#Car actions
my_car.move()       # won't move (car is off)
my_car.turn_on()   # turns on the car
my_car.move()       # now it moves
my_car.turn_off()  # turns off the car