def play(scor):
    h1 = ""
    print("===============\n Stiinta")

    if scor >= 1:
        print("Care este formula chimica a apei distilate? ")
        h1 = input("Doresti sa cumperi un hint (da/nu)? ").lower()
        if "da" in h1:
            print("Hint: Raspunsul este formula clasica a apei, stiuta de toata lumea.\n")
            scor -= 1

    i1 = input("Care este formula chimica a apei distilate? ").lower()

    if i1 == "h2o":
        print("Corect!")
        scor += 1
    else:
        print("Gresit! Raspunsul corect este H2O")


    if scor >= 1:
        h1 = input("Doresti sa cumperi un hint (da/nu)? ").lower()
        if "da" in h1:
            print("Hint: El preia gazul pe care noi il respiram si elibereaza gazul pe care il expiram.\n")
            scor -= 1

    i2 = input("Cand focul arde, ce consuma si ce elibereaza? ").lower()

    if "oxigen" in i2 and ("co2" in i2 or "dioxid de carbon" in i2):
        print("Corect!")
        scor += 1
    else:
        print("Gresit! Raspunsul corect este: Consuma oxigen si produce CO2")


    if scor >= 1:
        h1 = input("Doresti sa cumperi un hint (da/nu)? ").lower()
        if "da" in h1:
            print("Hint: Elementul radioactiv este cel care trebuie manipulat cu precautie.\n")
            scor -= 1

    i3 = input("Care din urmatoarele elemente este radioactiv: Fier, Uraniu, Oxigen? ").lower()

    if "uraniu" in i3:
        print("Corect!")
        scor += 1
    else:
        print("Gresit! Raspunsul corect este Uraniu")


    return scor
