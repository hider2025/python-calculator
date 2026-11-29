def main():
    try:
        
        van , str1 , tou = input("a nambers: ").split()
        a1 = float(van)
        a2 = float(tou)
        if a1.is_integer():
            a1 = int(a1)
        print(f"تبدیل شد به: {a1} (نوع: {type(a1)})")
        if a2.is_integer():
            a2 = int(a2)
        
        print(f"تبدیل شد به: {a2} (نوع: {type(a2)})")
        
        result = test(str1, a1, a2)
        print(result)
    
    except ValueError:
        print("خطا: این یک عدد نیست!")
    
        
    
def test(str1, a1, a2):
    try:
        if str1 in ("*", "X"):
            Total = a1 * a2
        elif str1 == "+":
            Total = a1 + a2
        elif str1 == "-":
            Total = a1 - a2
        elif str1 in ("/", "÷"):
            Total = a1 / a2
        else:
            print("لطفا از جمع، تفریق، ضرب و تقسیم استفاده کنید")
            return

        return Total

    except ZeroDivisionError:
        print("تقسیم بر 0 مجاز نیست")
main()
