def main():
    m = mdc(1680, 640)
    print(m)

def mdc(a, b):
    if (a == b):
        return a

    if (a > b):
        return mdc(a - b, b)
    else:
        return mdc(a, b - a)

if __name__ == "__main__":
    main()
