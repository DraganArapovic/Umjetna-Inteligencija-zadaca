"""

Dragan Arapovic, 700/RM
 
Za danu listu stringova vrati broj stringova iz liste kojima je duljina >=3 i koji imaju barem
dvije znamenke jednake prvoj znamenci.
Npr. za listu ['abc', 'aba', 'cc', 'ijki'] će vratiti 2 

"""

def broj_stringova(lista_stringova):
    broj = 0
    
    for string in lista_stringova:
        if len(string) >= 3:
            prva_znamenka = string[0]
            broj_ponavljanja = string.count(prva_znamenka)
            if broj_ponavljanja >= 2:
                broj += 1
    return broj

lista = ['abc', 'aba', 'cc', 'ijki']

rezultat = broj_stringova(lista)

print(rezultat)