print("welcome to the primo calculator from daraz XD")
current_primo=int(input("enter your current primo amount: "))
fate_check=str(input("do you have fates saved up? (yes/no): "))
wanted_fates=int(input("enter the amount of fates you want: "))
pity_check=str(input("do you have pity saved up? (yes/no): "))
primo_to_fate= (current_primo//160)
if fate_check=="yes":
    current_fate=int(input("enter your current fate amount: "))
    total_fates=(current_fate + primo_to_fate)
    print("you have a total of", total_fates, "fates")
elif fate_check=="no":
    total_fates=primo_to_fate
    print("you have a total of", total_fates, "fates")
else:
    print("EROR")
if pity_check=="yes":
    current_pity=int(input("enter your current pity amount: "))
    if current_pity>=80:
        print("you have", current_pity, "pity saved up","and", total_fates, "fates.")
        print("you have enough pity to guarantee a 5 star.")
        print("you can take this pity to the next banner or if you want the 5 star now, you can spend fates to get it.")
    elif current_pity<80:
        pity_needed=(80 - current_pity)
        print("you have", current_pity, "pity saved up","and", total_fates, "fates.")
        print("you need", pity_needed, "more pity to guarantee a 5 star.")
        print("If you are lucky, you can get a 5 star before reaching 80 pity.")
    else:
        print("ERROR")
elif pity_check=="no":
    print("No pity Bruh")

else:
    print("you have no pity saved up","and", total_fates, "fates.")
print("thank you for using the primo calculator from daraz XD")