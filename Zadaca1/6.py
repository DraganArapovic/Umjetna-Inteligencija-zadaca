"""

Dragan Arapovic, 700/RM
 
Postaviti parametre kružnice (r i koordinate središta (a, i b). Zatim je potrebno učitavati
10 točaka koordinatnog sustava (realni brojevi).
 Za učitane točke provjeriti nalaze li se na kružnici. (25 bodova)
 Nakon što se učita točka (0, 0), ispisati koliki je omjer pogodaka kružnice ((broj
točaka na kružnici)/(ukupni broj točaka)) u postotku (25 bodova)
Formula kružnice : (x-a)2+(y-b)2=r2

"""

import math

def je_na_kruznici(x, y, a, b, r):
    return math.isclose((x - a) ** 2 + (y - b) ** 2, r ** 2)

a = float(input("Unesite x koordinatu središta kružnice (a): "))
b = float(input("Unesite y koordinatu središta kružnice (b): "))
r = float(input("Unesite polumjer kružnice (r): "))
broj_tocaka = 0
broj_pogodaka = 0

while broj_tocaka < 10:
    x = float(input("Unesite x koordinatu točke (ili 0 za kraj): "))
    y = float(input("Unesite y koordinatu točke (ili 0 za kraj): "))
    
    if x == 0 and y == 0:
        break
    
    broj_tocaka += 1
    
    if je_na_kruznici(x, y, a, b, r):
        broj_pogodaka += 1

if broj_tocaka > 0:
    omjer = (broj_pogodaka / broj_tocaka) * 100
    print(f"Omjer pogodaka kružnice: {omjer:.2f}%")
else:
    print("Nije unesena nijedna točka.")
    