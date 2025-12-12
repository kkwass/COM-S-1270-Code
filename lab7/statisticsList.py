# Karlee Wasson   10-28-25
# COM S 1270 - 1
# https://www.investopedia.com/terms/m/mean.asp , https://en.wikipedia.org/wiki/Median


import random

def generateInput():
    length = random.randint(200, 500)
    random_list = [random.randint(1, 2000) for _ in range(length)]
    return random_list

def findMean(numbers):
    total = 0
    count = 0
    for num in numbers:
        total += num
        count += 1
    mean = total / count
    return mean

def findMedian(numbers):
    numbers.sort()
    length = len(numbers)
    mid = length // 2
    if length % 2 == 0:
        median = (numbers[mid - 1] + numbers[mid]) / 2
    else:
        median = numbers[mid]
    return median

def main():
    random_list = generateInput()
    mean = findMean(random_list)
    median = findMedian(random_list)
    print("Mean: {0:.2f}  Median: {1:.2f}".format(mean, median))

if __name__ == "__main__":
    main()