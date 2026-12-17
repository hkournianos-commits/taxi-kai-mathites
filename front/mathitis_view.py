from basi import get_mathites


def print_menu():
    print()
    print("Ti theleis na kaneis;")
    print("1) Des olous tous mathites")
    print("2) Des analitika enan mathiti")
    print("3) Prosthese mathiti")
    print("4) Ananeose enan mathiti")
    print("5) Diagrapse enan mathiti")
    print("back")
    epilogi = input("Epilogi: ")
    return epilogi


def show_mathites_menu():
    epilogi = print_menu()
    
    while epilogi not in ["1", "2", "3", "4", "5", "back"]:
        print()
        print("Dialexe mia swsti epilogi!")
        epilogi = print_menu()
        
    if epilogi == "1":
        for mathitis in get_mathites():
            print(f"- {mathitis['name']} {mathitis['surname']}, {mathitis['ilikia']} xronwn")
    elif epilogi == "2":
        print("Tha ginei sto mellon...")
    elif epilogi == "3":
        print("Tha ginei sto mellon...")
    elif epilogi == "4":
        print("Tha ginei sto mellon...")
    elif epilogi == "5":
        print("Tha ginei sto mellon...")
    elif epilogi == "back":
        return
    
    show_mathites_menu()
    
    