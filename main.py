from categoria_limbaje_de_programare import play as play_programare
from Matematica import play as play_mate
from Jocurivideoprimaintrebare import play as play_jocurivideo
from science import play as play_science
from muzica import play as play_muzica

scor_total = 0

print("===================================")
print("                QUIZ               ")
print("===================================")
print("numele echipei:")
print("            CeiMaiTariDinLume")
print("===================================")
print("       Georgiana Tronciu         ")
print("       Sara                      ")
print("       Matei Gabriel Cringasu    ")
print("       Mihai                      ")
print("       Matei Condrea               ")
print("       Alex                       ")
print("===================================")


nume = input("Care e numele tau? ")

print(f"Salut {nume}!")

print("Succes! Ai fost inregistrat cu succes!")

print("Categoriile disponibile (Pentru alegere, scrieti doar cifra categoriei.) \n \n 1. Limbaje de programare \n 2. Matematica \n 3. Jocuri video \n 4. Stiinta \n 5. Muzica \n \n Scrieti 0 pentru iesire. \n ===============================================")

while True:
    alegere = int(input("Alege categoria: "))

    if alegere == 0:
        break
    elif alegere == 1:
        scor_total += play_programare(scor_total)
    elif alegere == 2:
        scor_total += play_mate(scor_total)
    elif alegere == 3:
        scor_total += play_jocurivideo(scor_total)
    elif alegere == 4:
        scor_total += play_science(scor_total)
    elif alegere == 5:
        scor_total += play_muzica()
    else:
        print("Opțiune invalidă. Încearcă din nou.")

print(f"Felicitari! Ai terminat jocul acesta minunat! Scorul tau de {scor_total} este foarte impresionant!")