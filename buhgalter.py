#1
eps = 1.0
while eps + 1.0 != 1.0:
    eps /= 2.0
eps *= 2.0
print(eps)




#2
def f(y , z):
    return 108 - (815 - 1500/z)/y
def X(i):
    if i == 0:
        return 4
    if i == 1:
        return 4.25
    else:
        return f(X(i - 1), X(i - 2))
print(X(30))
#предел - 4, неправильное значение 100 получается из-за накопительного эффекта арифметики float




#3
from decimal import Decimal, ROUND_HALF_UP
from matplotlib import pyplot as plt

def D(x):
    return Decimal(str(x))
def quant2(x):
    return x.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
def data(S, x, y):
    S = D(S)
    i = D(x) / D(12) / D(100)
    n = int(y) * 12
    #для аннуитета А
    A = quant2(S * i / (1 - ((1 + i) ** (-n))))
    #для суммарной переплаты
    B = quant2(A * n - S)
    #для таблицы погашения
    table, ostatok = [], S
    for j in range(1, n + 1):
        percent_month = quant2(ostatok * i)
        if j < n:
            principal = quant2(A - percent_month)
            platezh = A
        else:
            principal = quant2(ostatok)
            platezh  = quant2(principal + percent_month)
        ostatok = quant2(ostatok - principal)
        table.append((j, ostatok, platezh, percent_month, principal))
    return A, B, table
def print_table(table):
    print(f"{'Месяй':>4} {'Остаток':>14} {'Платёж':>12} "
          f"{'Проценты':>12} {'Основной долг':>12}")
    for j, ostatok, platezh , percent_month , principal in table:
        print(f"{j:>4} {ostatok:>14} {platezh:>12} {percent_month:>12} {principal:>12}")
def plot_ostatok(table):
    months = [r[0] for r in table]
    balances = [float(r[1]) for r in table]
    plt.figure()
    plt.plot(months, balances)
    plt.xlabel('Месяц')
    plt.ylabel('Остаток по кредиту, руб')
    plt.title('Остаток по кредиту')
    plt.grid(True)
    plt.show()
def plot_split(table):
    months = [r[0] for r in table]
    interest = [float(r[3]) for r in table]
    principal = [float(r[4]) for r in table]
    plt.figure()
    plt.plot(months, interest, label='Проценты')
    plt.plot(months, principal, label='Основная сумма')
    plt.xlabel('Месяц')
    plt.ylabel('Выплата, руб')
    plt.title('Структура ежемесячного платежа')
    plt.legend()
    plt.grid(True)
    plt.show()
S, x, y = input(), input(), input()
A, B, table = data(S, x, y)
print(f"Аннуитетный платёж: {A} руб.")
print(f"Суммарная переплата: {B} руб.")
print_table(table)
plot_ostatok(table)
plot_split(table)



#4
from decimal import Decimal, getcontext
getcontext().prec = 50
def f(y, z):
    return Decimal(108) - (Decimal(815) - Decimal(1500)/z)/y
def X(i):
    if i == 0:
        return Decimal('4')
    if i == 1:
        return Decimal('4.25')
    else:
        return f(X(i - 1), X(i - 2))
print(X(30))

from fractions import Fraction
def f(y, z):
    return Fraction(108) - (Fraction(815) - Fraction(1500)/z)/y
def X(i):
    if i == 0:
        return Fraction(4)
    if i == 1:
        return Fraction(17, 4)
    else:
        return f(X(i - 1), X(i - 2))
print(float(X(30)))
