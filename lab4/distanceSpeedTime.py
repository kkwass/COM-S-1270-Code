# Karlee Wasson   9-17-25
# COM S 1270 1
# Lab Week 2 - This code calculates the distance from the information of speed and time provided.

# CITATION URL: https://www.geeksforgeeks.org/dsa/calculate-speed-distance-time/
# CITATION Author: GeeksForGeeks
# CITATION - Date Written/ Posted: 2-17-23
# CITATION - Date Accessed: 9-17-25

def distancespeedtime(speed, time):
    dst = speed * time
    print(dst)
    return dst

def main():
    speed = int(input("Please enter 'speed' as miles per second: "))
    time = int(input("Please enter 'time' in seconds: "))

    distance = distancespeedtime(speed, time)

    print()
    print(f"Distance: {speed} * {time} = {distance}")
    print()

if __name__ == "__main__":
    main()