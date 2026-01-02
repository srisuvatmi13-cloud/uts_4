def persegi(s):
    luas = s * s
    keliling = 4 * s
    return luas, keliling

def persegi_panjang(p, l):
    luas = p * l
    keliling = 2 * (p + l)
    return luas, keliling

def segitiga(a, t, s1, s2, s3):
    luas = 0.5 * a * t
    keliling = s1 + s2 + s3
    return luas, keliling

def jajar_genjang(a, t, s):
    luas = a * t
    keliling = 2 * (a + s)
    return luas, keliling

def layang_layang(d1, d2, s1, s2):
    luas = 0.5 * d1 * d2
    keliling = 2 * (s1 + s2)
    return luas, keliling

def belah_ketupat(d1, d2, s):
    luas = 0.5 * d1 * d2
    keliling = 4 * s
    return luas, keliling

def trapesium(a, b, t, s1, s2):
    luas = 0.5 * (a + b) * t
    keliling = a + b + s1 + s2
    return luas, keliling

def lingkaran(r):
    luas = 3.14 * r * r
    keliling = 2 * 3.14 * r
    return luas, keliling

def heksagon(s):
    luas = (3 * (3 ** 0.5) / 2) * s * s
    keliling = 6 * s
    return luas, keliling

def pentagon(s, apotema):
    luas = 0.5 * (5 * s) * apotema
    keliling = 5 * s
    return luas, keliling