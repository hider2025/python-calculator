def main():
    try:
        van, str1, tou = input("Enter: number operator number: ").split()

        a1 = float(van)
        a2 = float(tou)

    except ValueError:
        print("خطا: لطفاً دو عدد و یک عملگر را با فاصله وارد کنید!")
        return

    if a1.is_integer():
        a1 = int(a1)
    print(f"تبدیل شد به: {a1} (نوع: {type(a1)})")

    if a2.is_integer():
        a2 = int(a2)
    print(f"تبدیل شد به: {a2} (نوع: {type(a2)})")

    result = test(str1, a1, a2)

    if result is not None:
        print(result)


def test(str1, a1, a2):
    if str1 in ("*", "X"):
        total = a1 * a2
    elif str1 == "+":
        total = a1 + a2
    elif str1 == "-":
        total = a1 - a2
    elif str1 in ("/", "÷"):
        if a2 == 0:
            print("تقسیم بر 0 مجاز نیست")
            return
        total = a1 / a2
    else:
        print("لطفاً از جمع، تفریق، ضرب و تقسیم استفاده کنید")
        return

    return total


main()
