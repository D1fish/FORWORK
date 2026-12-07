# D4

## A 动手

```python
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

records = [
    ("A003", 18.2),
    ("A001", 25.5),
    ("A002", 41.0),
    ("A001", 26.0),
    ("A004", -2.0),
]

for device_id, temperature in records:
    print(device_id, temperature)

devices = {}
for device_id, temperature in records:
    devices[device_id] = temperature
print(devices)
error = []
for device_id, temperature in devices.items():
    if temperature > 40 or temperature < 0:
        error.append(device_id)
print(error)
print(sorted(devices))
print(sorted(devices, reverse=True))
```

## B list dict set的基本用途

`list`、`dict`、`set` 都是用来保存多条数据的容器。你可以先这样记：

- **list：按顺序存，允许重复。**
- **dict：按编号等“键”查找对应数据。**
- **set：只保留不重复的元素。**

### 1. 列表 `list`

适合保存**一串读数、记录或题目**。

```
readings = [25.5, 30.0, 25.5]
```

列表有顺序、允许重复，可以修改。位置编号叫**索引，从 0 开始**。

| 操作             | 代码                      | 含义                           |
| ---------------- | ------------------------- | ------------------------------ |
| 创建空列表       | `readings = []`           | 暂时没有数据                   |
| 读取             | `readings[0]`             | 第一项                         |
| 读取最后一项     | `readings[-1]`            | 最后一项                       |
| 修改             | `readings[0] = 26.0`      | 替换第一项                     |
| 末尾添加         | `readings.append(40.0)`   | 添加一个元素                   |
| 按值删除         | `readings.remove(25.5)`   | 删除第一个匹配项，不存在会报错 |
| 按位置取出并删除 | `value = readings.pop(0)` | 删除第一项，并返回它           |
| 判断存在         | `30.0 in readings`        | 得到 `True` 或 `False`         |
| 查看数量         | `len(readings)`           | 元素个数                       |

遍历：

```python
for reading in readings:
    print(reading)
```

排序有两种常用方式：

```python
numbers = [3, 1, 2]

ordered = sorted(numbers)  # 返回新列表
print(ordered)            # [1, 2, 3]
print(numbers)            # [3, 1, 2]

numbers.sort()            # 直接修改原列表
print(numbers)            # [1, 2, 3]
```

注意不要写：

```python
numbers = numbers.sort()  # 错误用法：sort() 返回 None
```

### 2. 字典 `dict`

适合保存**设备编号与温度、姓名与成绩**这样的对应关系。

```python
devices = {
    "A001": 25.5,
    "A002": 41.0,
}
```

每项由一对**键 `key` 和值 `value`**组成：

```
"A001" → 25.5
设备编号 → 温度
```

| 操作           | 代码                            | 含义                      |
| -------------- | ------------------------------- | ------------------------- |
| 创建空字典     | `devices = {}`                  | 空的对应关系              |
| 查询           | `devices["A001"]`               | 返回 25.5，键不存在会报错 |
| 安全查询       | `devices.get("A999")`           | 键不存在时返回 `None`     |
| 设置查询默认值 | `devices.get("A999", "未找到")` | 不存在时返回指定值        |
| 新增           | `devices["A003"] = 18.0`        | 添加新键值对              |
| 更新           | `devices["A001"] = 26.0`        | 已有键会更新值            |
| 删除           | `del devices["A002"]`           | 删除对应项，不存在会报错  |
| 判断键存在     | `"A001" in devices`             | 默认检查键                |
| 查看数量       | `len(devices)`                  | 键值对个数                |

遍历键和值：

```python
for device_id, temperature in devices.items():
    print(device_id, temperature)
```

也可以分别查看：

```python
print(devices.keys())    # 所有键
print(devices.values())  # 所有值
print(devices.items())   # 所有键值对
```

**关键特点：键不能重复，值可以重复。**

```python
devices = {}

devices["A001"] = 25.5
devices["A001"] = 26.0

print(devices)
# {'A001': 26.0}
```

今天用字符串作键即可。字典的键还可以是整数等可哈希对象，但不能直接用列表作键。

### 3. 集合 `set`

适合做**去重、判断是否出现过、比较两组数据**。

```python
device_ids = {"A001", "A002", "A001"}

print(device_ids)
# 只有 A001 和 A002，显示顺序不保证
```

| 操作       | 代码                  | 含义                        |
| ---------- | --------------------- | --------------------------- |
| 创建空集合 | `ids = set()`         | 注意不能写 `{}`，那是空字典 |
| 添加       | `ids.add("A001")`     | 添加一个元素                |
| 安全删除   | `ids.discard("A001")` | 不存在也不报错              |
| 删除       | `ids.remove("A001")`  | 不存在会报错                |
| 判断存在   | `"A001" in ids`       | 得到布尔值                  |
| 查看数量   | `len(ids)`            | 不重复元素的数量            |

列表去重：

```python
records = ["A001", "A002", "A001", "A003"]
unique_ids = set(records)

print(len(unique_ids))  # 3
```

集合之间可以计算：

```python
a = {"A001", "A002"}
b = {"A002", "A003"}

print(a & b)  # 交集：两边都有，{'A002'}
print(a | b)  # 并集：所有不重复编号
print(a - b)  # 差集：a 有、b 没有，{'A001'}
```

**集合没有可依赖的位置顺序，不能使用 `ids[0]`。**需要按顺序输出时：

```
for device_id in sorted(unique_ids):
    print(device_id)
```

### 4. 怎么选择？

| 需求                     | 选什么 | 原因             |
| ------------------------ | ------ | ---------------- |
| 保留设备每次上报的读数   | `list` | 保留顺序和重复值 |
| 按编号查设备最新温度     | `dict` | 编号对应一个值   |
| 统计出现过多少台不同设备 | `set`  | 自动去重         |
| 记录已经处理过的编号     | `set`  | 方便判断是否存在 |

三者都支持：

```python
len(container)          # 数量
value in container      # 是否存在；字典默认检查键

for item in container:  # 遍历；字典默认遍历键
    print(item)
```

## 5. 今天独立完成的小练习

使用：

```python
records = [
    ("A001", 25.0),
    ("A002", 41.0),
    ("A001", 26.0),
    ("A003", -2.0),
]
```

分别创建：

```python
temperatures = []  # 保存全部温度
devices = {}       # 保存每台设备最后一次温度
device_ids = set() # 保存出现过的设备编号
```

在**同一个循环**里完成三种操作：

```python
for device_id, temperature in records:
    # 1. 向 temperatures 添加温度
    # 2. 更新 devices 中对应设备的温度
    # 3. 向 device_ids 添加设备编号
    pass
```

预期结果：

```python
temperatures：[25.0, 41.0, 26.0, -2.0]
devices：{'A001': 26.0, 'A002': 41.0, 'A003': -2.0}
device_ids：包含 A001、A002、A003，顺序不保证
```

**如果你能独立补完循环，并解释为什么列表有 4 项、字典和集合只有 3 项，就掌握了今天最重要的区别。**

## C 知识

**列表适合“按顺序保存和处理多条数据”，字典适合“根据一个编号找到对应数据”。**它们查找数据的方式不同。

例如，保存设备连续上报的温度，用列表：

```python
readings = [25.0, 26.0, 25.0]

print(readings[0])  # 第一条读数：25.0
```

这里每次读数都有意义，即使数值重复也要保留。你关心的是“第几条”“全部读数”“平均值”，因此列表合适。

如果想查询某台设备的最新温度，用字典：

```python
devices = {
    "A001": 26.0,
    "A002": 41.0,
}

print(devices["A001"])  # A001 的温度：26.0
```

你知道设备编号，就能直接查值。设备上报新温度时，更新对应编号即可：

```python
devices["A001"] = 27.0
```

| 比较         | 列表 `list`                  | 字典 `dict`                  |
| ------------ | ---------------------------- | ---------------------------- |
| 根据什么访问 | 位置索引，如 `[0]`           | 键，如 `["A001"]`            |
| 重复数据     | 可以保留重复元素             | 键唯一，同一个键赋值会更新   |
| 典型用途     | 历史记录、任务队列、全部读数 | 编号查询、属性信息、计数统计 |

**注意：字典也会保留插入顺序，不能简单说“列表有序，字典无序”。\**关键是你需要\**按位置处理数据，还是按键查找数据**。

两者还可以配合，保存每台设备的全部历史读数：

```python
history = {
    "A001": [25.0, 26.0, 27.0],
    "A002": [40.0, 41.0],
}

print(history["A001"])     # A001 的全部读数
print(history["A001"][-1]) # A001 的最后一条读数
```

这里，**字典负责按编号找设备，列表负责保存该设备的多次读数。**