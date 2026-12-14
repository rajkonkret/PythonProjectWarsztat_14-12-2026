# funkcja zagnieżdzona
# dekorator

def fun1():
    print("To jest fun1")

    def fun2():
        print("To jest fun2")

    return fun2  # adres funkcji, referencje


fun1()  # To jest fun1
# fun1(fun2())  # NameError: name 'fun2' is not defined. Did you mean: 'fun1'?
zmienna = fun1()
print(zmienna)  # <function fun1.<locals>.fun2 at 0x0000029AEFD2FCC0>
print(type(zmienna))  # <class 'function'>
zmienna()
zmienna()
zmienna()


# zrobic funkcję plik()
# funkcja przyjuje parametr: zapis, odczyt
# w zalezności od parametru zwróci odpowiednią funkcję (adres)

def plik(zadanie):
    print("Sprawdzam dysk...")

    def zapis():
        print('Zapis danych do pliku...')

    def odczyt():
        print("Odczyt danych z pliku...")

    if zadanie == "zapis":
        return zapis
    else:
        return odczyt


zapis_pliku = plik("zapis")
zapis_pliku()
zapis_pliku()
zapis_pliku()
zapis_pliku()
zapis_pliku()
zapis_pliku()
zapis_pliku()
zapis_pliku()

odczyt_pliku = plik("odczyt")
odczyt_pliku()
odczyt_pliku()
odczyt_pliku()
odczyt_pliku()
odczyt_pliku()
odczyt_pliku()
odczyt_pliku()

zapis_pliku()

fh = open("test.txt", "w")
fh.write("Zapisane\n")
fh.close()
