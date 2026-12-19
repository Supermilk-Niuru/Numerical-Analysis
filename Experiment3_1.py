import numpy as np
import matplotlib.pyplot as plt
# 输入实验数据
x = np.array([-1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0])
y = np.array([-4.447, -0.452, 0.551, 0.048,-0.447, 0.549, 4.552])
# 使用最小二乘法进行三次多项式拟合
# polyfit 返回的系数顺序为：x^3, x^2, x, 常数项
coefficients = np.polyfit(x, y, 3)
# 构造拟合多项式
p = np.poly1d(coefficients)
# 计算各数据点对应的拟合值
y_fit = p(x)
# 计算平方误差
delta2 = np.sum((y - y_fit) ** 2)
# 输出拟合参数
alpha_0 = coefficients[3]
alpha_1 = coefficients[2]
alpha_2 = coefficients[1]
alpha_3 = coefficients[0]
print("三次多项式最小二乘拟合结果：")
print(f"alpha_0 = {alpha_0:.12f}")
print(f"alpha_1 = {alpha_1:.12f}")
print(f"alpha_2 = {alpha_2:.12f}")
print(f"alpha_3 = {alpha_3:.12f}")
print(f"平方误差 delta^2 = {delta2:.12e}")
# 绘制拟合曲线
xx = np.linspace(np.min(x), np.max(x), 400)
yy = p(xx)
plt.figure(figsize=(9, 5.5))
# 绘制原始离散数据点
plt.scatter(x, y, color="red", label="Original data", zorder=3)
# 绘制三次多项式拟合曲线
plt.plot(xx, yy, color="blue", label="Cubic least-squares fit")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Cubic Polynomial Least-Squares Fitting")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()
