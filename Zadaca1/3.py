"""

Dragan Arapovic, 700/RM
 
Napisi program i funkciju loto642 koja simulira loto 6/42.
a. Funkcija izvlaci 6 brojeva te jedan dopunski broj preko generatora slučajnih
brojeva. Funkcija vraća listu loto brojeva.
b. Brojeve igrača možete unijeti prilikom inicijalizacije liste (ručno).
c. Potrebno je odrediti ukupan broj pogodataka pri izvlačenju i ispisati na ekran.
d. Odrediti sumu pogođenih, minimum i maksimalni pogođeni broj. 

"""

import random
def loto642():
    izvuceni_brojevi = random.sample(range(1, 43), 6)
    dopunski_broj = random.choice([broj for broj in range(1, 43) if broj not in izvuceni_brojevi])
    return izvuceni_brojevi, dopunski_broj

igrac_brojevi = [3, 15, 22, 28, 34, 41]

izvuceni_brojevi, dopunski_broj = loto642()

print(f"Izvučeni brojevi: {izvuceni_brojevi}, Dopunski broj: {dopunski_broj}")

pogođeni_brojevi = set(igrac_brojevi) & set(izvuceni_brojevi)

ukupno_pogodaka = len(pogođeni_brojevi)
suma_pogođenih = sum(pogođeni_brojevi)

if ukupno_pogodaka > 0:
    min_pogođeni = min(pogođeni_brojevi)
    max_pogođeni = max(pogođeni_brojevi)
else:
    min_pogođeni = None
    max_pogođeni = None
    
print(f"Ukupan broj pogodaka: {ukupno_pogodaka}")
print(f"Suma pogođenih brojeva: {suma_pogođenih}")
print(f"Minimalni pogođeni broj: {min_pogođeni}")
print(f"Maksimalni pogođeni broj: {max_pogođeni}")

