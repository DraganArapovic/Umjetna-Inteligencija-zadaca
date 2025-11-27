"""

Dragan Arapovic, 700/RM
 
Robot se kreće po točkama pravokutnog koordinatnog sustava u ravnini, počevši od
točke (5, 7). Zadana je njegova putanja kao string sastavljen od znakova (npr: „SJIJI“)
 S (idi sjeverno),
 J (idi južno),
 I (idi istočno)
 Z (idi zapadno)
Ako korisnik unese S robot će ići na Sjever za 3 točke, a za sve ostale će ići po jednu
točku. Na primjer, ako je robot u točki (0, 0) nakon naredbe Z putuje u točku (-1, 0), a
nakon S putuje u točku (0,3). Napišite program koji određuje konačnu poziciju robota za
proizvoljan broj točaka 

"""

def final_pozicija(put):
    x, y = 5, 7
    
    for smjer in put:
        if smjer == 'S':
            y += 3
        elif smjer == 'J':
            y -= 1
        elif smjer == 'I':
            x += 1
        elif smjer == 'Z':
            x -= 1
    return (x, y)

put = input("Unesite putanju robota (npr. SJIJI): ")

pozicija = final_pozicija(put)

print(f"Konačna pozicija robota je: {pozicija}")
