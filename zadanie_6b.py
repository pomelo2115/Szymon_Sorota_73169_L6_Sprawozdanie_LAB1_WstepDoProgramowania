cena = 6.5

droga = float(input("Podaj długość pokonanej drogi w kilometrach (km): "))
spalanie = float(input("Podaj średnie spalanie samochodu (l/100 km): "))
if droga < 0 or spalanie < 0:
    print("Błąd: Dystans i spalanie muszą być wartościami nieujemnymi. ")
else:
    zuzycie = (droga / 100) * spalanie
    koszt = zuzycie * cena       
    print(f"\nPodsumowanie podróży ({droga} km) ")      
    print(f"Przewidywane zużycie paliwa: {zuzycie:.2f} litrów")       
    print(f"Szacowany koszt podróży (przy cenie {cena:.2f} zł/l): {koszt:.2f} zł")
