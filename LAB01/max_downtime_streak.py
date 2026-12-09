machine_logs = [1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1]

def longest_consecutive_downtime(machine_logs):
    run = 0
    downtime = 0
    for i in range(len(machine_logs)):
        if machine_logs[i] == 0:
            run = run + 1
        else:
            run = 0
        if run > downtime:
            downtime = run
    return downtime

print(longest_consecutive_downtime(machine_logs))