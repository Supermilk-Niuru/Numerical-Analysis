import numpy as np
import matplotlib.pyplot as plt
from math import comb
def f(x):
    return 1 / (1 + x**2)
def h(x):
    return x / (1 + x**4)
def g(x):
    return np.arctan(x)
# 构造等距节点
def get_nodes(n):
    return np.linspace(-5, 5, n + 1)
# 拉格朗日重心插值
def lagrange_interpolation(x, nodes, values):
    n = len(nodes) - 1
    # 计算重心权重
    weights = np.array([
        (-1)**i * comb(n, i)
        for i in range(n + 1)
    ], dtype=float)
    # 归一化，避免权重过大
    weights = weights / np.max(np.abs(weights))
    x = np.asarray(x, dtype=float)
    result = np.empty_like(x)
    for k, xx in enumerate(x):
        # 如果计算点恰好是插值节点，直接返回对应函数值
        index = np.where(
            np.isclose(xx, nodes, rtol=0, atol=1e-12)
        )[0]

        if len(index) > 0:
            result[k] = values[index[0]]
        else:
            terms = weights / (xx - nodes)

            result[k] = (
                np.sum(terms * values) /
                np.sum(terms)
            )
    return result
# 绘图与误差分析
def experiment(func, name):
    # 选取不同的插值次数
    n_list = [2, 4, 6, 8, 10, 12, 16, 20]
    # 用于绘制曲线的密集点
    x = np.linspace(-5, 5, 1001)
    # 原函数
    y_true = func(x)
    plt.figure(figsize=(12, 7))
    # 绘制原函数
    plt.plot(
        x, y_true,
        'k-', linewidth=2.5,
        label='Original Function'
    )
    # 误差记录
    print(f"\n{name} 的实验结果")
    print("-" * 45)
    print("插值次数 n      最大绝对误差")
    for n in n_list:
        # 生成插值节点
        nodes = get_nodes(n)
        # 计算节点函数值
        values = func(nodes)
        # 计算插值多项式
        y_interpolation = lagrange_interpolation(
            x, nodes, values
        )
        # 计算最大绝对误差
        error = np.max(
            np.abs(y_true - y_interpolation)
        )
        print(f"{n:<15} {error:.6e}")
        # 绘制插值多项式
        plt.plot(
            x, y_interpolation,
            linewidth=1.2,
            label=f'n = {n}'
        )
    plt.xlim(-5, 5)
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title(f'Lagrange Interpolation - {name}')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()
# 分别进行三组实验
experiment(f, "f(x) = 1/(1+x^2)")
experiment(h, "h(x) = x/(1+x^4)")
experiment(g, "g(x) = arctan(x)")
