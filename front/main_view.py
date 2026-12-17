from front.mathitis_view import show_mathites_menu

def print_menu():
    print()
    print("Ti theleis na deis;")
    print("1) Mathites")
    print("2) Daskaloi")
    print("3) Mathimata")
    print("exit")
    epilogi = input("Epilogi: ")
    return epilogi

def show_main_menu():
    epilogi = print_menu()
    
    while epilogi not in ["1", "2", "3", "exit"]:
        print()
        print("Dialexe mia swsti epilogi!")
        epilogi = print_menu()
        
    if epilogi == "1":
        show_mathites_menu()
    elif epilogi == "2":
        print("Tha ginei sto mellon...")
    elif epilogi == "3":
        print("Tha ginei sto mellon...")
    elif epilogi == "exit":
        print("Geia soy!")
        return
    
    show_main_menu()
        

