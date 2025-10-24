droga = float(input("Podaj dorge: "))
spalanie = float(input("Podaj średnie spalanie na 100km: "))
cena = 6.5
zuzycie = droga*(spalanie/100)
koszt = zuzycie*cena
print(zuzycie,"l", koszt,"zł")