import colorama

niveis_da_agua = [1,2,3,4,5]
nivel = 4

def verificar_nivel(nivel):
    if nivel == 1:
     print(colorama.Fore.RED + "O nível da água está muito baixo")
    elif nivel == 2:
       print(colorama.Fore.YELLOW + "O nível da água está baixo")
    elif nivel == 3:
       print(colorama.Fore.GREEN + "O nível da água está normal")
    elif nivel == 4:
       print(colorama.Fore.CYAN + "O nível da água está alto")
    elif nivel == 5:
       print(colorama.Fore.BLUE + "O nível da água está muito alto")
    print(colorama.Style.RESET_ALL)

verificar_nivel(nivel)
