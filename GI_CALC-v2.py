def heading():
   msg = "[ welcome to the primo calculator from the basement 🥴]"
   print(msg)
   print("-" * len(msg))
   return msg

def info():
    current_primo=int(input(f"{'enter your current primo amount' :<20} : "))
    
    print("-" * 55)
    
    fate_check=str(input(f"{'do you have fates saved up? (yes/no)' :<20} : "))
    
    print("-" * 55)
    
    wanted_fates=int(input(f"{'enter the amount of fates you want' :<20} : "))
    
    print("-" * 55)
    
    pity_check=str(input(f"{'do you have pity saved up? (yes/no)' :<20} : "))
    return current_primo , fate_check , wanted_fates , pity_check

def calc(current_primo , fate_check , pity_check):
    primo_to_fate= (current_primo // 160)
    total_fates = 0
    
    if fate_check.lower() == "yes":
       print()
       current_fate=int(input(f"{'enter your current fate amount':<20} : "))
       total_fates=(current_fate + primo_to_fate)
       fate_msg = f"CURRENT FATES : {total_fates} "
    
    elif fate_check.lower()  == "no":
         total_fates=primo_to_fate
         fate_msg = f"CURRENT FATES : {total_fates} "
    
    if pity_check.lower() == "yes":
       print()
       current_pity=int(input(f"{'enter your current pity amount':<20} : "))
       
       if current_pity>=80:
        p_msg = f"CURRENT PITY : {current_pity}/80 (GURANTEED)"
        follow_up = "enough pity to guarantee a 5 star."
       
       elif current_pity<80:
        pity_needed= (80 - current_pity)
        p_msg = f"CURRENT PITY : {current_pity}/80."
        follow_up = f"need {pity_needed} more for a 5 star."
       
    elif pity_check.lower() == "no":
      current_pity = 0
      pity_needed = 80 
      p_msg = f"No pity Bruh! and you got {total_fates} fates."
      follow_up = "good luck XD"
   
    return total_fates , current_pity , fate_msg , p_msg , follow_up , pity_needed

def chart(total_fates,current_pity,pity_needed,wanted_fates,fate_msg,p_msg,follow_up):
   fates_needed = (wanted_fates - total_fates)
   percentage_1 = (total_fates / wanted_fates)
   width_1 = int(20 * percentage_1)
   bar_1 = "█" * width_1 + "░" * (20 - width_1)
   
   max_pity = 80
   percentage_2 = (current_pity/max_pity)
   width_2 = int(20 * percentage_2)
   bar_2 = "█" * width_2 + "░" * (20 - width_2)

   TOP_L = "╔"
   TOP_R = "╗"
   BOT_L = "╚"
   BOT_R = "╝"
   LINE_H = "═"
   LINE_V = "║"
   SEP_L = "╠"
   SEP_R = "╣"
   heading = "WISH CHART" 
   
   print()
   print(TOP_L + (LINE_H * 38) + TOP_R)
   print(f"{LINE_V}{heading:^38}{LINE_V}")
   print(SEP_L + (LINE_H * 38) + SEP_R)

   print(f"{LINE_V}{'FATE GOAL :' + str(wanted_fates):<38}{LINE_V}")
   print(f"{LINE_V}{fate_msg:<38}{LINE_V}")
   print(f"{LINE_V}{'FATES NEEDED :' + str(fates_needed):<38}{LINE_V}")
   print(SEP_L + (LINE_H * 38) + SEP_R)
   
   print(f"{LINE_V}{p_msg:<38}{LINE_V}")
   print(SEP_L + (LINE_H * 38) + SEP_R)
   
   print(f"{LINE_V}{'PITY NEEDED :' + str(pity_needed):<38}{LINE_V}")
   print(SEP_L + (LINE_H * 38) + SEP_R)

   print(f"{LINE_V}{'GOAL :':<6} [{bar_1:<20}] {total_fates:>3}/{wanted_fates:<3} {LINE_V}")
   print(f"{LINE_V}{'PITY :':<6} [{bar_2:<20}] {current_pity:>3}/80  {LINE_V}")
   print(SEP_L + (LINE_H * 38) + SEP_R)

   print(f"{LINE_V}{follow_up:<38}{LINE_V}")
   print(BOT_L + (LINE_H * 38) + BOT_R)


heading()
current_primo , fate_check , wanted_fates , pity_check = info()
total_fates , current_pity , fate_msg , p_msg , follow_up , pity_needed = calc(current_primo , fate_check , pity_check)
chart(total_fates, current_pity, pity_needed, int(wanted_fates), fate_msg, p_msg, follow_up)

input("\nPress ENTER to close the tracker...")
