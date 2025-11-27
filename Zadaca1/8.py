"""

Dragan Arapovic, 700/RM
 
Za danu listu stringova, vrati rječnik čiji će ključevi biti znakovi iz stringova, a vrijednosti
lista stringova koji sadrže taj znak po redoslijedu pojavljivanja u originalnom stringu.
Napravite vlastitu funkciju,
Npr. za listu ['dobar','dan'] će se dobiti rječnik
{'d': ['dobar', 'dan'], 'o': ['dobar'],'b':['dobar'],'a':['dobar', 'dan'], 'r': ['dobar'], 'n': ['dan']} 

"""

def znakovi_u_rjecnik(lista_stringova):
    rezultat = {}
    
    for string in lista_stringova:
        for znak in string:
            if znak not in rezultat:
                rezultat[znak] = []
            if string not in rezultat[znak]:
                rezultat[znak].append(string)
    
    return rezultat

lista = ['dobar', 'dan']
rjecnik = znakovi_u_rjecnik(lista)

print(rjecnik)