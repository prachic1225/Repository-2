from colorama import Fore, Style, init

init()

name = input("Enter name: ")

print(Fore.MAGENTA + "🎉🎂 HAPPY BIRTHDAY 🎂🎉")
print(Fore.CYAN + f"🎈 Dear {name}, 🎈")
print(Fore.YELLOW + "May all your dreams come true ✨")
print(Fore.GREEN + "Have a wonderful day! 🎁")
print(Style.RESET_ALL)
