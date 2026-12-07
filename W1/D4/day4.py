# devices = {
#     "A001": 25.5,
#     "A002": 41.0,
#     "A003": 18.2,
# }
# ## 查询
# print(devices["A001"])
# ## 更改
# devices["A002"] = 34.5
# ## 删除
# del devices["A003"]
# ## 判断编号是否存在
# print("A003" in devices)

# ## 查询key是否被使用
# print(devices.get("A001"));

# ## set用于去除list中重复的元素
# X = ['a', 'b', 'a', 'c', 'd', 'c']
# print(X)
# print(set(X))

# records = [
#     ("A003", 18.2),
#     ("A001", 25.5),
#     ("A002", 41.0),
#     ("A001", 26.0),
#     ("A004", -2.0),
# ]

# for device_id, temperature in records:
#     print(device_id, temperature)

# devices = {}
# for device_id, temperature in records:
#     devices[device_id] = temperature
# print(devices)
# error = []
# for device_id, temperature in devices.items():
#     if temperature > 40 or temperature < 0:
#         error.append(device_id)
# print(error)
# print(sorted(devices))
# print(sorted(devices, reverse=True))

records = [
    ("A001", 25.0),
    ("A002", 41.0),
    ("A001", 26.0),
    ("A003", -2.0),
]
temperatures = []
devices = {}
device_ids = set()

for device_id, temperature in records:
    temperatures.append(temperature)
    devices[device_id] = temperature
    device_ids.add(device_id)

print(temperatures)
print(device_ids)
print(devices)