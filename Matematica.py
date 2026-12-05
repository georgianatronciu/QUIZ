def play():
    print("Categoria Matematica")
    scor = 0

    # intrebarea 1
    i1 = input("care este cmmdc al numerelor 2 si 4? ").lower()
    if i1 == "2":
        print("adevarat")
        scor += 1
    else:
        print("gresit")
    print("cat e 2+2?")
    # hint pentru intrebarea 2
    if scor >= 1:
        hint = input("Doresti un hint? da / nu: ").lower()
        if hint == "da":
            scor -= 1
            print("Hint: Este dublul lui 2.")

    # intrebarea 2
    i2 = input("ce este 2+2? ").lower()
    if i2 == "4":
        print("adevarat")
        scor += 1
    else:
        print("gresit")
    print("care este 2*2?")
    # hint pentru intrebarea 3
    if scor >= 1:
        hint = input("Doresti un hint? da / nu: ").lower()
        if hint == "da":
            scor -= 1
            print("Hint: Este acelasi rezultat ca la 2+2.")

    # intrebarea 3
    i3 = input("care este 2*2? ").lower()
    if i3 == "4":
        print("adevarat")
        scor += 1
    else:
        print("gresit")

    print(f"Scorul tau final este: {scor}")
    return scor

play()