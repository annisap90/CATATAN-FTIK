def ganjil_genap(angka):
    if angka % 2 == 0:
        print("Genap")
    else:
        print("Ganjil")
def calculator(operasi, angka1, angka2):
    if operasi == "+":
        print(angka1 + angka2)
    elif operasi == "-":
        print(angka1 - angka2)
    elif operasi == "*":
        print(angka1 * angka2)
    elif operasi == "/":
        print(angka1 / angka2)
    else:
        print("Operasi tidak dikenal")
    return
    

def main():
    print("Hello World")
    ganjil_genap(1)
    ganjil_genap(2)
    ganjil_genap(3)
    ganjil_genap(4)
    ganjil_genap(5)
    ganjil_genap(6)
    ganjil_genap(7)
    ganjil_genap(8)
    ganjil_genap(9)
    ganjil_genap(10)

if __name__ == "__main__":
    main()
