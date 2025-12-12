# Karlee Wasson   9-17-25
# COM S 1270 1
# Lab Week 2 - This code calculates final velocity based on Newton's laws of motion. 

# CITATION URL: https://abhilashshukla.com/tech-and-programming/programming/demonstrating-newtons-laws-of-motion-using-python-code/
# CITATION Author: Abhilash Shukla
# CITATION - Date Written/ Posted: 1-14-23
# CITATION - Date Accessed: 9-17-25

def velocityaccelerationtime(initial_velocity, acceleration, time):
    vat = initial_velocity + (acceleration * time)
    print(vat)
    return vat

def main():
    initial_velocity = int(input("Please enter the 'initial velocity' in meters per second: "))
    acceleration = int(input("Please enter the 'acceleration' in meters per second squared: "))
    time = int(input("Please enter the 'time' in seconds: "))

    final_velocity = velocityaccelerationtime(initial_velocity, acceleration, time)

    print()
    print(f"Final Velocity: {initial_velocity} + ({acceleration} * {time}) = {final_velocity}")
    print()

if __name__ == "__main__":
    main()