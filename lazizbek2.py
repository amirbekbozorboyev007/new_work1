def AddLeftDigit(son, raqam):
    new_num = raqam * (10 ** len(str(son))) + son
    print(f"Yangi son: {new_num}")
    return new_num

def Swap(a, b):
    return b, a

def Minmax(x, y):
    return (x, y) if x <= y else (y, x)

def SortInc3(a, b, c):
    return tuple(sorted([a, b, c]))

def SortDec3(a, b, c):
    return tuple(sorted([a, b, c], reverse=True))

def ShiftRight3(a, b, c):
    return c, a, b

def ShiftLeft3(a, b, c):
    return b, c, a

def Sign(x):
    return 1 if x > 0 else -1 if x < 0 else 0

def QuadraticRootsCount(a, b, c):
    if a == 0:
        return -1
    d = b**2 - 4*a*c
    if d > 0: return 2
    elif d == 0: return 1
    else: return 0

def CircleArea(r):
    return 3.1415 * r * r   # yoki math.pi ishlatsa bo'ladi