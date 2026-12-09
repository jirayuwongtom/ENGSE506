temps = [850 , 890 , 920 , 880 , 940 , 870]
threshold = 900

def monitor_temperatures(temps , threshold):
    result = []
    for i in range(len(temps)):
        if temps[i] > threshold:
            result.append(i)
    return result

print(monitor_temperatures(temps , threshold))