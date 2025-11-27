"""

Dragan Arapovic, 700/RM

Napisati Python funkciju koja filtrira vrijednosti rjecnika na osnovu visine i kao rezultat
daje novi rjecnik. Argumenti funkcije trebaju biti rjecnik, i visina po kojoj se filtrira.
(primjer: filtrira sve osobe koje su vece od odredene visine)
Rjecnik:
{'Pero Peric': 175, 'Marko Markic': 180, 'Jure Juric': 165, 'Marija Maric': 190}

"""

def filtriraj_po_visini(rjecnik, visina):
    filtrirani_rjecnik = {ime: vis for ime, vis in rjecnik.items() if vis > visina}
    return filtrirani_rjecnik  

rjecnik_osoba = {'Pero Peric': 175, 'Marko Markic': 180, 'Jure Juric': 165, 'Marija Maric': 190}
visina_za_filtriranje = 175
rezultat = filtriraj_po_visini(rjecnik_osoba, visina_za_filtriranje)
print(f"Osobe koje su veće od {visina_za_filtriranje} cm: {rezultat}")