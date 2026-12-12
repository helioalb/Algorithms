def main():
    s = soma([2, 4, 6])
    print(s)

def soma(a):
    if (len(a) == 1):
        return a[0]

    return a[0] + soma(a[1:])

if __name__ == "__main__":
    main()
