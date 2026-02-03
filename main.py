# masala 1
a = int(input("1-son: "))
b = int(input("2-son: "))

print("Yig'indi:", a + b)
print("Ayirma:", a - b)
print("Ko'paytma:", a * b)
print("Bo'linma:", a / b)

# masala 2
b1 = int(input("1-baho: "))
b2 = int(input("2-baho: "))
b3 = int(input("3-baho: "))

avg = (b1 + b2 + b3) / 3
print("O'rtacha:", avg)

if avg >= 60:
    print("O'tdi")
else:
    print("Yiqildi")

# masala 3
n = int(input("Son: "))
print(n > 0 and n % 2 == 0)

# masala 4
a = int(input())
b = int(input())
c = int(input())

print("Eng katta:", max(a, b, c))


# masala 5
yosh = int(input("Yosh: "))

if 18 <= yosh <= 60:
    print("Ishlash mumkin")
else:
    print("Ruxsat yo'q")


# masala 6
soz = input("So'z: ")

if len(soz) > 5:
    print("Uzun so'z")
else:
    print("Qisqa so'z")


# masala 7
a = float(input("1-son: "))
b = float(input("2-son: "))
amal = input("Amal (+ - * /): ")

if amal == "+":
    print(a + b)
elif amal == "-":
    print(a - b)
elif amal == "*":
    print(a * b)
elif amal == "/":
    if b != 0:
        print(a / b)
    else:
        print("Nolga bo'lib bo'lmaydi")
else:
    print("Noto'g'ri amal")


# masala 8
t = int(input("Harorat: "))

if t < 0:
    print("Qattiq sovuq")
elif 0 <= t <= 15:
    print("Sovuq")
elif 16 <= t <= 30:
    print("Iliq")
else:
    print("Issiq")


# masala 9
parol = input("Parol: ")
print(len(parol) >= 8)


# masala 10
narx = int(input("Narx: "))

if narx > 200000:
    narx *= 0.85
elif 100000 <= narx <= 200000:
    narx *= 0.90

print("Yakuniy narx:", narx)


# masala 11
a = int(input())
b = int(input())

print(a > b)


# masala 12
n = int(input("Son: "))
print(n > 10 and n < 50)


# masala 13
ism = input("Ism: ")
yosh = int(input("Yosh: "))

if yosh < 18:
    print("Salom, yosh foydalanuvchi")
else:
    print("Salom, foydalanuvchi")


# masala 14
n = int(input("Son: "))

if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")
elif n % 3 == 0:
    print("Fizz")
elif n % 5 == 0:
    print("Buzz")


# masala 15
balans = int(input("Balans: "))
narx = int(input("Narx: "))

print(balans >= narx)


# masala 16
a = int(input())
b = int(input())

if a*a > b*b:
    print("Birinchi son kvadrati katta")
else:
    print("Ikkinchi son kvadrati katta")


# masala 17
matn = input("Matn: ")
print(len(matn.replace(" ", "")))


# masala 18
ball = int(input("Ball: "))

if 90 <= ball <= 100:
    print("A")
elif 75 <= ball <= 89:
    print("B")
elif 60 <= ball <= 74:
    print("C")
else:
    print("F")


# masala 19
a = float(input())
b = float(input())

if b == 0:
    print("Bo'lish mumkin emas")
else:
    print(a / b)


# masala 20
n = int(input("Son: "))
print(n > 0 and n % 2 == 0 and n < 100)