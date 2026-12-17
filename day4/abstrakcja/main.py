from xyz import XYZ
from regular import Regular

xyz1 = XYZ(1, 2, 3)
print(xyz1.info("xyz 001"))
# xyz 001xyz 001xyz 001
xyz1.msg()
# Metoda nieabstrakcyjna klasy abstrakcyjna
print(xyz1.policz())  # 5

# Regular
reg1 = Regular(4, 5)
print(reg1.info("rg 002"))
print(reg1.policz())

# Wiadomośc: rg 002
# 3.2

lista1 = [reg1, xyz1]
# polimorfizm
# obiekty roóżnych klas mają wspolne pola/metody
for i in lista1:
    print(i.policz())
# 3.2
# 5

#  interface -> Protocol