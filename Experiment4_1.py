import numpy as np
import math
# 复化梯形公式
def composite_trapezoid(f, a, b, n):
    h = (b - a) / n
    result = (f(a) + f(b)) / 2

    for i in range(1, n):
        result += f(a + i * h)

    return h * result
# 复化辛普森公式
def composite_simpson(f, a, b, n):
    h = (b - a) / n
    result = f(a) + f(b)
    for i in range(1, n):
        x = a + i * h
        if i % 2 == 1:
            result += 4 * f(x)
        else:
            result += 2 * f(x)
    return h / 3 * result
# 复化高斯-勒让德Ⅰ型公式
def composite_gauss(f, a, b, n):
    h = (b - a) / n
    result = 0
    for i in range(n):
        left = a + i * h
        mid = left + h / 2
        x1 = mid - h / (2 * math.sqrt(3))
        x2 = mid + h / (2 * math.sqrt(3))
        result += h / 2 * (f(x1) + f(x2))
    return result
problems = [
    {
        "name": "(1)",
        "f": lambda x: 1 / (x**2 - 1),
        "a": 2,
        "b": 3,
        "c": -2,
        "exact": math.log(2) - math.log(3)
    },
    {
        "name": "(2)",
        "f": lambda x: 1 / (1 + x**2),
        "a": 0,
        "b": 1,
        "c": 4,
        "exact": math.pi
    },
    {
        "name": "(3)",
        "f": lambda x: 3**x,
        "a": 0,
        "b": 1,
        "c": 1,
        "exact": 2 / math.log(3)
    },
    {
        "name": "(4)",
        "f": lambda x: x * math.exp(x),
        "a": 1,
        "b": 2,
        "c": 1,
        "exact": math.exp(2)
    }
]
# 每道题对应的区间划分数
n_values = [(1792, 42, 19), (3652, 58, 26), (2457, 28, 12), (7019, 48, 22)]
methods = [("复化梯形", composite_trapezoid), ("复化辛普森", composite_simpson), ("复化高斯-勒让德", composite_gauss)]
epsilon = 0.5e-7
for problem, ns in zip(problems, n_values):
    print("\n" + "=" * 65)
    print("实验题目:", problem["name"])
    f = problem["f"]
    a = problem["a"]
    b = problem["b"]
    c = problem["c"]
    exact = problem["exact"]
    print("精确值：{:.12f}".format(exact))
    for (name, method), n in zip(methods, ns):                           
        h = (b - a) / n
        # 积分近似值，并乘系数
        result = c * method(f, a, b, n)
        # 绝对误差
        error = abs(result - exact)
        # 计算函数值调用次数
        if name == "复化高斯-勒让德":
            count = 2 * n
        else:
            count = n + 1
        print("\n算法:", name)
        print("区间划分数 n:", n)
        print("步长 h:{:.10f}".format(h))
        print("计算结果：{:.12f}".format(result))
        print("绝对误差：{:.10e}".format(error))
        print("函数值计算次数：", count)
        if error <= epsilon:
            print("误差检验:满足要求")
        else:
            print("误差检验:不满足要求")
