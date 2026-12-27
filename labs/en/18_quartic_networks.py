"""Check the textbook's two-site quartic example with exact rational arithmetic."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product


def site_energy(h, t):
    return (h**4 + 6*h*h*t*t + t**4)/2 + h*h + t*t - 4*t


def energy(h1, h2, t1, t2):
    return site_energy(h1, t1) + site_energy(h2, t2) - (h1 + h2)**2/2


def site_certificate(h, t):
    return h**4/2 + 3*(h*t)**2 + (t*t - 1)**2/2 + 2*(t - 1)**2


def certificate(h1, h2, t1, t2):
    return (h1 - h2)**2/2 + site_certificate(h1, t1) + site_certificate(h2, t2)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--language", choices=["en", "vi"], default="en")
    vi = parser.parse_args().language == "vi"
    values = [F(n, 2) for n in range(-4, 5)]
    for point in product(values, repeat=4):
        gap = certificate(*point)
        assert energy(*point) + 5 == gap and gap >= 0
    optimum = tuple(map(F, (0, 0, 1, 1)))
    trial = tuple(map(F, (1, 0, 1, 1)))
    assert energy(*optimum) == -5 and energy(*trial) == -1
    print("Số điểm kiểm tra" if vi else "Grid checks", len(values)**4)
    print("Cực tiểu toàn cục" if vi else "Certified minimum", energy(*optimum))
    print("Mức có thể giảm ở điểm thử" if vi else "Trial energy above optimum", certificate(*trial))
    t = F(0)
    direction = -(t**3 + t - 2)/(3*t*t + 1)
    for step in (F(0), F(1), F(1,2)):
        candidate = t + step*direction
        print("Bước, t, năng lượng" if vi else "Step, t, site energy",
              step, candidate, site_energy(F(0), candidate))
    assert site_energy(F(0), t + direction) == 4
    assert site_energy(F(0), t + direction/2) == F(-5, 2)


if __name__ == "__main__":
    main()
