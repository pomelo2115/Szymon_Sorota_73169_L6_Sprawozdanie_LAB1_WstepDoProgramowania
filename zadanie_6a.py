import random

droga = random.randint(1,1000)
spalanie = float(input("Podaj średnie spalanie na 100km: "))
cena = float(input("Podaj cene paliwa za litr "))
zuzycie = round(droga*(spalanie/100),2)
koszt = round(zuzycie*cena,2)
print(zuzycie,"l", koszt,"zł")