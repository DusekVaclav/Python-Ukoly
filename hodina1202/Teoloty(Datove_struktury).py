# PROGRAM PRO PRÁCI SE SEZNAMEM HODNOT (týdenní teploty)

#funkce pro aritmetický průměr 
def prumer(seznam):
    pocet_teplot = len(seznam)   # počet prvků seznamu
    soucet = 0
    i = 0
    while i < pocet_teplot :
        soucet += seznam[i]
        i += 1
    return soucet / pocet_teplot

teploty = [12, 15, 14, 10, 8, 7, 9]            #hranaté závorky definují datovou strukturu

print(prumer(teploty))
print(prumer([12, 15, 14] ))
#print(teploty)
#print(teploty[0])                                 #první prvek seznamu
#print(teploty[1])                                 #druhý prvek seznamu
#print(teploty[-1])                                 #poslední prvek seznamu

#index = 4
#print(teploty[index])                                 #prvek seznamu na indexu 4
#print(teploty[index + 1])


