# 1. Ta mathimata
mathimata = {
    "1": {"name": "Mathimatika"},
    "2": {"name": "Xhmeia"},
    "3": {"name": "Arxaia"},
}

# 2. Oi daskaloi (o kathenas didaskei ena mathima)
daskaloi = {
    "1": {"name": "Giorgos", "surname": "Greek", "id_mathimatos": "1" , "misthos": 1200 },
    "2": {"name": "Hlias", "surname": "Kourni", "id_mathimatos": "2", "misthos": 1350},
    "3": {"name": "Manos", "surname": "Nikol", "id_mathimatos": "3", "misthos": 1250},
}

# 3. Oi mathites (adeio sthn arxi)
mathites = {
    "1": {"name": "Giorgos", "surname": "Xristou", "id_mathimatos": "1" ,"ilikia": 22},
    "2": {"name": "Marios", "surname": "Georgopoulos", "id_mathimatos": "1", "ilikia": 25},
    "3": {"name": "Xristina", "surname": "Mpiliou", "id_mathimatos": "3", "ilikia": 20},
}

# 4. H vasi pou ta exei ola mazi
basi = {
    "mathimata": mathimata,
    "daskaloi": daskaloi,
    "mathites": mathites,
}


def get_menu():
    print("Ti theleis na deis;")
    print("1) Mathites")
    print("2) Daskaloi")
    print("3) Mathimata")
    print("back")
    epilogi = input("Epilogi: ")
    return epilogi


epilogi = get_menu()

while epilogi not in ["1", "2", "3", "back"]:
    print()
    print("Dialexe mia swsti epilogi!")
    epilogi = get_menu()

if epilogi == "1":
    for mathitis in mathites.values():
        print(f"- {mathitis['name']} {mathitis['surname']}, {mathitis['ilikia']} xronwn")
elif epilogi == "2":
    for daskalos in daskaloi.values():
        print(f"- {daskalos['name']} {daskalos['surname']}, {daskalos['misthos']} euro")
elif epilogi == "3":
    for mathima in mathimata.values():
        print(f"- {mathima['name']}")
elif epilogi == "back":
    print("Epistrofi sto arxiko menu...")