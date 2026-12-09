vibrations = [10, 20, 30, 40, 50] 

def moving_average(vibrations):
    result = []
    for i in range(len(vibrations) - 2):
        vibrations[i]
        vibrations[i + 1]
        vibrations[i + 2]
        total =  vibrations[i] + vibrations[i + 1] + vibrations[i + 2]
        average = total / 3
        result.append(average)
    return result

print(moving_average(vibrations))