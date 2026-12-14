def main():
    mass = int(input("m: "))
    print(energy(mass))

def energy(m):
    E = m * 300000000 ** 2
    return E

main()
