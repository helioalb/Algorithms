def mdc(a, b):
    if (a == b):
        return a

    if (a > b):
        return mdc(a - b, b)

    return mdc(a, b - a)

m = mdc(1680, 640)
print(m)

