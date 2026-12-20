"""Certify Farey windows and log margins using rational intervals only."""

from fractions import Fraction as F


def enclosure(x, steps=83):
    z = F(x-1, x+1)
    lo = 2*sum(z**(2*i+1)/(2*i+1) for i in range(steps))
    return lo, lo + 2*z**(2*steps+1)/((2*steps+1)*(1-z**2))


l2,u2 = enclosure(2)
l3,u3 = enclosure(3)


def window(m):
    a,b,c,d = 0, 1, 1, 1
    assert 5*m*l2 > 4
    while True:
        x,y = a+c, b+d
        if y*u2 < x*l3:
            c,d = x,y
        elif y*l2 > x*u3:
            if 5*m*(y*l2-x*u3) > y+3:
                a,b = x,y
            else:
                assert 5*m*(y*u2-x*l3) <= y+3
                assert b*c-a*d == 1
                return (a,b,c,d,b+d)
        else:
            raise ArithmeticError("increase precision")


def check_bounds():
    # No call here checks that the larger floors hold on a particular orbit.
    rows = {
        16: (3, 5, 2, 3, 8),
        2**33: (79335, 125743, 111202, 176251, 301994),
        2**40: (190537, 301994, 10590737, 16785921, 17087915),
        2**50: (10781274, 17087915, 53715833, 85137581, 102225496),
        2**71: (6586818670, 10439860591, 65470613321, 103768467013, 114208327604),
    }
    for m, row in rows.items():
        a, b, c, d, w = row
        assert window(m) == row
        assert b*c-a*d == 1 and w == b+d
        minus = b*l2-a*u3-F(b+3,5*m)
        plus = c*l3-d*u2
        assert min(minus, plus) > 0
        if m == 2**33:
            assert minus > F(1, 1400000) and plus > F(1, 280000)
        if m == 2**40:
            assert minus > F(1, 105000000) and plus > F(1, 20000000)
    assert 3**5 < 2**8 < 3**6
    assert l2 - F(6309, 10000)*u3 > F(4, 5*2**33)
    assert l2 > F(1, 2)
    assert u2/l3 < F(2, 3)
    assert l2/u3 - F(17, 27) > F(1, 800) + F(1, 20000)
    assert 301994 > 2 * 20000
    assert F(27, 10)*l3 > F(427, 100)*u2
    assert (F(3691, 10000) + F(1, 800))*F(27, 10) == F(999945, 1000000)
    assert 2**336 > 10**101 and 301994 > 336*800
    assert 2**334 < 63410424818660492580825542274682247263205981867410584037516082787822549765875074521441459392200135171
    assert 1600 * 10**12 * 335**5 <= 2**334
    assert 336**5 < 2*335**5


def split(x):
    b, y = 0, x+1
    while y % 3 == 0:
        b += 1
        y //= 3
    return b, y


def step(x, c=1):
    return (3*x+c)//2 if x % 2 else x//2


def actual():
    checked = 0
    for x in range(16, 8193, 2):
        s, z = split(x)
        odd, y = 0, x
        offset = F(0)
        for t in range(1, 8):
            if not y % 2:
                offset += 2**(t-1-odd)*F(2, 3)**odd
            odd += y % 2
            y = step(y)
            assert (y+1)*2**t == 3**odd * (x+1+offset)
            assert 0 < offset <= 2**(t-odd)-1
            if y < 16:
                break
            if y % 2:
                continue
            b, u = split(y)
            p = odd + s - b
            assert u != z
            assert (u > z) == (F(3)**p > 2**t)
            if u > z:
                a = next(k for k in range(1, t+1) if 3**k > 2**t)
                assert 2**t*u > 3**a*z
            checked += 1
    # The odd rule +5 breaks the sign argument despite a floor of 16.
    x = 76
    for _ in range(5):
        assert x >= 16
        x = step(x, 5)
    assert x == 76
    return checked


if __name__ == "__main__":
    check_bounds()
    print(f"Five rational window certificates and {actual()} even pairs, plus a +5 control")
