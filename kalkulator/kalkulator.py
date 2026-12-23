"""Kalkulator sederhana: tambah, kurang, kali, bagi."""


def hitung(a, operator, b):
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator == "/":
        if b == 0:
            raise ValueError("Tidak bisa dibagi nol")
        return a / b
    raise ValueError("Operator tidak dikenal")


def main():
    try:
        a = float(input("Angka pertama : "))
        operator = input("Operator (+ - * /) : ").strip()
        b = float(input("Angka kedua : "))
        print("Hasil:", hitung(a, operator, b))
    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
