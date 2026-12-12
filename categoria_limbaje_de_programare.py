def play(scor):
    print("LIMBAJE DE PROGRAMARE")
    scor = 0
    print("una dintre cele 10 principale limbaje de programare ")
    if scor >= 1:
        hint = input("vrei un hint? ")
        if hint == "da":
            print("incepe cu p")
            scor -= 1
    i1 = input("una dintre cele 10 principale limbaje de programare ").lower()
    if i1 == "python" or "javascript" or "typescript" or "java" or "c#" or "c/c++" or "sql" or "go" or "rust" or "php":
        print("corect")
        scor += 1
    else:
        print("gresit")
    print("la ce este folosit in principal c++?")
    if scor >= 1:
        hint = input("vrei un hint? ")
        if hint == "da":
            print("dezvolta doua software-uri")
            scor -= 1
    i2 = input("la ce este folosit in principal c++? ").lower()
    if i2 == "dezvoltarea jocurilor si a aplicatiilor":
        print("corect")
        scor += 1
    else:
        print("gresit")
    print("care limbaj de programare este cunoscut pentru utilizarea sa in dezvoltarea paginilor web" )
    if scor >= 1:
        hint = input("vrei un hint? ")
        if hint == "da":
            print("acest limbaj incepe cu j si se termina in t")
            scor -= 1
    i3 = input("care limbaj de programare este cunoscut pentru utilizarea sa in dezvoltarea paginilor web ").lower()
    if i3 == "javascript":
        print("corect")
        scor += 1
    else:
        print("gresit")
    return scor