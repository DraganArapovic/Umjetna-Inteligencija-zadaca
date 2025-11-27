"""
Dragan Arapovic, 700/RM

Napisi program koji ispisuje cjelobrojne elemente koji se pojavljuju 3 ili vise puta unutar
liste. Generiraj listu od 100 elemenata u rasponu vrijednosti od 0 do 30.

Primjer ulaza: [4, 6, 6, 6, 3, 8, 21, 21,21, 7, ...]
Izlaz: 6, 21 

"""

import random

lista = [random.randint(0, 30) for _ in range(100)]
print(f"Ulazna lista brojeva: {lista}")

brojac = {}
for broj in lista:
    if broj in brojac:
        brojac[broj] += 1
    else:
        brojac[broj] = 1

rezultat = [broj for broj, count in brojac.items() if count >= 3]
print(f"Elementi koji se pojavljuju 3 ili više puta: {rezultat}")