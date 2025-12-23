
def average(*numberss):
    sum = 0
    for num in numberss:
        sum += num
    average = sum / len(numberss)
    return (average)


average = average(2,4,4,2)
print(average)