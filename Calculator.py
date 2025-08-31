from random import choice
def calculator():
    print("ماشین حساب ساده 🧮")
    print("عملیات ها:")
    print("1. جمع(+)")
    print("2. تفریق (-)")
    print("3. ضرب (*)")
    print("4. تقسیم (/)")

    try:
        num1 = float(input("عدد اول را وارد کنید: "))
        num2 = float(input("عدد دوم را وارد کنید: "))

        choice = input("عمل کورد نظر را وارد کنید ( + و - و * و / )")

        if choice == "+":
            result = num1 + num2
        elif choice == "-":
            result = num1 - num2
        elif choice == "*":
            result = num1 * num2
        elif choice == "/":
            if num2 == 0:
                print("خطا! تقسیم بر صفر امکان پذیر نیست❌ ")
                return
            result = num1 / num2
        else:
            print("عمل نا معتبر است❌ ")
            return
        print(f"✅ نتیجه: {result}")

    except ValueError:
        print("لطفا فقط عدد وارد کنید❌ ")

calculator()
