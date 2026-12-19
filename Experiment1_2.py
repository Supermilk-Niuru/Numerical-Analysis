from decimal import Decimal, ROUND_HALF_UP
# 设置有效数字并进行四舍五入
def round_significant(x, digits):
    x = Decimal(x)
    if x == 0:
        return Decimal(0)
    # 获取数值的十进制数量级
    exponent = x.copy_abs().adjusted()
    # 确定舍入位置
    quant = Decimal(1).scaleb(exponent - digits + 1)
    return x.quantize(quant, rounding=ROUND_HALF_UP)
# 算法: E.1.6
def forward_method(digits, N):
    E = [None] * (N + 1)
    # E1 = 1/e
    E[1] = round_significant(
        Decimal(1) / Decimal(
            "2.7182818284590452353602874713527"
        ),
        digits
    )
    # En = 1 - n * E(n-1)
    for n in range(2, N + 1):
        E[n] = round_significant(
            Decimal(1) - Decimal(n) * E[n - 1],
            digits
        )
    return E
# 算法: E.1.7
def backward_method(digits, N):
    E = [None] * (N + 1)
    # EN = 0
    E[N] = Decimal(0)
    # E(n-1) = (1 - En) / n
    for n in range(N, 1, -1):
        E[n - 1] = round_significant(
            (Decimal(1) - E[n]) / Decimal(n),
            digits
        )
    return E
# main
N = 20
for digits in [5, 6, 7]:
    print("\n有效数字:", digits)
    forward = forward_method(digits, N)
    backward = backward_method(digits, N)
    print("n\t正向递推\t\t反向递推")
    for n in range(1, 11):
        print(
            n, "\t",
            forward[n], "\t",
            backward[n]
        )
