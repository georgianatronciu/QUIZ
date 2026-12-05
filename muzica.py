def play():
    print("===============")
    print("MUZICA")
    print("===============")

    scor=0
    print("Cine a fost Beethoven? a)compozitor de melodii b)fotbalist c)tiktoker ")
    hint1 = input("Vrei un hint? (costa 1 punct): ").lower()
    if hint1 in ["da", "Da"]:
        print("HINT: A trait acm 200 de ani,deci nu cred ca avea TikTok.")
        scor -=1
    else:
        print("OK man.")
    i1 = input("Cine a for Beethoven? a)compozitor de melodii b)fotbalist c)tiktoker ").lower()
    if i1 in ["a", "a)", "A", "A)"]:
        print("bravo!")
        scor+=1
    else:
        print("BRO A FOST ATAT DE SIMPLU, GRESIT, ERA A)!")

    print("Cum se numește fenomenul când o melodie ți se blochează în cap și nu mai pleacă, deși n-ai invitat-o? ")
    hint2 = input("Vrei un hint? (costa 1 punct): ").lower()
    if hint2 in ["da", "Da"]:
            print("HINT: Un cuvant in engleza format din 'ureche' si 'vierme', intr-un cuvant")
            scor -=1
    else:
        print("Bine boss,esti pe cont propriu.")
    i2 = input("Cum se numește fenomenul când o melodie ți se blochează în cap și nu mai pleacă, deși n-ai invitat-o? ").lower()
    if i2 in ["earworm", "Earworm"]:
        print("Wow,ai stiut!")
        scor+=1
    else:
        print("Era greu,recunosc. Era 'earworm'.")

    print("Care este cea mai tristă parte dintr-o piesă? ")
    hint3 = input("Vrei un hint? (costa 1 punct): ").lower()
    if hint3 in ["da", "Da"]:
                print("HINT: E ce auzi cand esti sarac si n-ai premium.")
                scor -=1
    else:
            print("Bine....lasa ca vezi tu")
    i3 = input("Care este cea mai tristă parte dintr-o piesă? ").lower()
    if i3 in ["reclama", "Reclama"]:
        print("Simtim la felll,gandim la felll")
        scor+=1
    else:
        print("Ti-a murit creativitatea, boss? Era reclama aia afurisita")

    print("Are clape, dar nu este calculator. Ce este?")
    hint4 = input("Vrei un hint? (costa 1 punct): ").lower()
    if hint4 in ["da", "Da"]:
                print("HINT: E un intrument muzical mare, cu clape albe si negre")
                scor -=1
    else:
            print("Nieeee")
    i4 = input("Are clape, dar nu este calculator. Ce este? ").lower()
    if i4 in ["pian", "pianul", "Pianul", "Pian"]:
        print("Bravo boss!")
        scor+=1
    else:
        print("Eh, nu exact. Era pianul.")
        return scor

play()
