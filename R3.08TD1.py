def grand(a : float , b: float):
    if a > b :
        return a
    else :
        return b


def seuil(a : float , b : float = 10):
    if a >= b :
        return print("seuil atteint")
    else :
        return print("seuil non atteint")


def grand2(*args):
    a = args[0]
    for b in args:
        if b > a:
            a = b
    return a


def seuil2(a : float = 3 , *args):
    b = 0
    for c in args:
        if c <= a:
            b += 1
        return b