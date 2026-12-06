readings = [12.0, 25.3, 23.5, 22, 25.6, 30.4, 12.5]
total = 0
count = 0
for reading in readings:
    total = total + reading
    count = count + 1

average = total / count
max = readings[0]
for reading in readings:
    if reading > max:
        max = reading

print("最大值", max)
print("总数", total)
print("平均值", average)
