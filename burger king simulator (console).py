

# i know this is terribly coded i just started


#Startup
drink = 0
sandwich = 0
fries = 0
ketchup = 0
total = 0
no = 0

import time
import sys
from colorama import Fore

thislist = []

# --- Beverage Choice & Outputs  ---
choice = input(Fore.GREEN + "welcome to burger king!11!! do u want aple juice?? " + Fore.RED).lower()
if choice=="y" or choice=="yeah" or choice=="sure" or choice=="ya" or choice=="yea" or choice=="yes":
  time.sleep(.2)
  print(Fore.GREEN + "so wat size u want? we got " + Fore.RED + "smal medium" + Fore.GREEN + " an" + Fore.RED + " larg")
  Type = input(Fore.GREEN + "u choos: " + Fore.RED).lower()
  if Type=="smal" or Type=="small" or Type=="medium" or Type=="larg" or Type=="large":
      
  #Storing the prices based on type choice
    if Type=="smal" or Type=="small":
      drink = 1
      thislist.append("one smal drink ")
    if Type=="medium":
      drink = 1.45
      thislist.append("one medium drink ")
    if Type=="larg" or Type=="large":
      drink = 1.85
      thislist.append("one larg drink ")
    time.sleep(.2)
    print(Fore.GREEN + "ok tat will be " + Fore.RED + "", drink, "" + Fore.GREEN +  " dolars!1")
    total += drink
  else:
    print("pls just choos one!1!11 >:O")
    time.sleep(1.5)
    exit()
elif choice=="n" or choice=="no" or choice=="no thanks" or choice=="nope":
  no += 1
  time.sleep(.2)
  print(Fore.WHITE + "ohhhhhhhhhh................")
else: 
  print("tat is not a valid choice!!11!1!11  restart!! >:( ")
  time.sleep(1.5)
  exit()

#---Sandwich Choice & Outputs---
time.sleep(1)
print("")
print(Fore.GREEN + "wat else u want/?? u wanna sanwich??")
choice = input(Fore.GREEN + "choos: " + Fore.RED).lower()
if choice=="y" or choice=="yeah" or choice=="sure" or choice=="ya" or choice=="yea" or choice=="yes":
    time.sleep(.2)
    print(Fore.GREEN + "ok we hav manny types:" + Fore.RED + " tuna buna " + Fore.GREEN + "or" + Fore.RED + " luna")
    Type = input(Fore.GREEN + "wat u want??/: " + Fore.RED).lower()
    if Type=="tuna" or Type=="buna" or Type=="luna":
      
    #Storing the prices based on type choice
      if Type=="tuna":
        sandwich = 3.2
        thislist.append("one tuna sanwich ")
      if Type=="buna":
        sandwich = 3
        thislist.append("one buna sanwich ")
      if Type=="luna":
        sandwich = 3.45
        thislist.append("one luna sanwich ")
      time.sleep(.2)
      print(Fore.GREEN + "ok tat will be " + Fore.RED + "", sandwich, "" + Fore.GREEN +  " dolars!1")
      total += sandwich
    else:
      print("pls just choos one!1!11 >:O")
      time.sleep(1.5)
      exit()
elif choice=="n" or choice=="no" or choice=="no thanks" or choice=="nope":
  time.sleep(.2)
  if no == 0:
    print(Fore.WHITE + "ohhhhhhhhhh...............")
  else:
    print(Fore.WHITE + "whyyyyyyyyy...............")
  no += 1
else: 
  print("tat is not a valid choice!!11!1!11  restart!! >:( ")
  time.sleep(1.5)
  exit()

#---Fries Choice & Outputs---
time.sleep(1)
print("")
print(Fore.GREEN + "wat else u want?/?? u want sum fries??")
choice = input(Fore.GREEN + "choos: " + Fore.RED).lower()
if choice=="y" or choice=="yeah" or choice=="sure" or choice=="ya" or choice=="yea" or choice=="yes":
    time.sleep(.2)
    print(Fore.GREEN + "ok we hav manny sizes: " + Fore.RED + "fry fryes" + Fore.GREEN + " and" + Fore.RED + " fries")
    Type = input(Fore.GREEN + "witch one u want?/??: " + Fore.RED).lower()
    if Type=="fry" or Type=="fryes" or Type=="fries":
      
    #Storing the prices based on type choice
      if Type=="fry":
        fries = 0.05
        thislist.append("one fry ")
      if Type=="fryes":
        fries = 1.25
        thislist.append("a few frys ")
      if Type=="fries":
        fries = 2.25
        thislist.append("many fries ")
        
      #Cost of fries, including making < $1 into cents
      time.sleep(.2)
      if fries >= 1:
        print(Fore.GREEN + "ok tat will be " + Fore.RED + "", fries, "" + Fore.GREEN +  " dolars!1")
      elif fries < 1:
        fries = fries * 100
        print(Fore.GREEN + "ok tat will be " + Fore.RED + "", fries, "" + Fore.GREEN +  " cents!1")
        fries = fries * 0.01
      total += fries
    else:
      print("pls just choos one!1!11 >:O")
      time.sleep(1.5)
      exit()
    time.sleep(1)
  
  #Ketchup Packets
    print("")
    print(Fore.GREEN + "would u like catchup with dat?/??")
    choice = input(Fore.GREEN + "choos: " + Fore.RED).lower()
    if choice=="y" or choice=="yeah" or choice=="sure" or choice=="ya" or choice=="yea" or choice=="yes":
      time.sleep(.2)
      amount = int(input(Fore.GREEN + "ok how manny pakets: " + Fore.RED))
      if amount >= 10:
        time.sleep(.5)
        print(Fore.LIGHTYELLOW_EX + "wow tat is a lot of catchup packets.", end=""),
        sys.stdout.flush()
        time.sleep(.75)
        print(".", end=""),
        sys.stdout.flush()
        time.sleep(.75)
        print(".", end=""),
        sys.stdout.flush()
        time.sleep(.75)
        print(".", end=""),
        sys.stdout.flush()
        time.sleep(.75)
        print(".", end=""),
        sys.stdout.flush()
        time.sleep(.75)
        time.sleep(1.75)
        
      packets = amount
      ketchup = packets * 0.25
      time.sleep(.2)
      if ketchup >= 1:
        print(Fore.GREEN + "ok tat will be " + Fore.RED + "", ketchup, "" + Fore.GREEN +  " dolars!1")
      elif ketchup < 1:
        ketchup = ketchup * 100
        print(Fore.GREEN + "ok tat will be " + Fore.RED + "", ketchup, "" + Fore.GREEN +  " cents!1")
        ketchup = ketchup * 0.01
      total += ketchup
      thislist.append("and ")
      thislist.append(amount)
      thislist.append(" catchup pakets")
    elif choice=="n" or choice=="no" or choice=="no thanks" or choice=="nope":
      time.sleep(.2)
      if no <= 0:
        print(Fore.WHITE + "ohhhhhhhhhh...............")
      elif no == 1 or no == 2:
        if no == 2:
          print(Fore.WHITE + "noooooooooo...............")
        else:
          print(Fore.WHITE + "whyyyyyyyyy...............")
      no += 1
      
    else: 
      print("tat is not a valid choice!!11!1!11  restart!! >:( ")
      time.sleep(1.5)
      exit()
        
elif choice=="n" or choice=="no" or choice=="no thanks" or choice=="nope":
  time.sleep(.2)
  if no <= 0:
      print(Fore.WHITE + "ohhhhhhhhhh...............")
  elif no == 1 or no == 2:
    if no == 2:
      print(Fore.WHITE + "noooooooo...............")
    else:
      print(Fore.WHITE + "whyyyyyyyyy...............")
  no += 1
else: 
  print("tat is not a valid choice!!11!1!11  restart!! >:( ")
  time.sleep(1.5)
  exit()

#---End of order---
time.sleep(2)
print(Fore.GREEN + "-----------------------------------------------------------------------------")
if total == 0:
  time.sleep(1.5)
  print(Fore.GREEN + "come on :((( u could hav ordered sometinggg")
  time.sleep(3.2)
  print("")
  print(Fore.BLUE + "well тнen.. ", end="")
  sys.stdout.flush()
  time.sleep(1.75)
  print(Fore.BLUE + "ιт ѕeeмѕ тнe cιrcυмѕтanceѕ oғ тнιѕ ѕιтυaтιon нave gradυally ιncreмenтed υnтιl ιт reacнed ιмpoѕѕιвle levelѕ.",end="")
  sys.stdout.flush()
  time.sleep(6.25)
  print(" ι aм very ѕorry тo dιѕapoιnт вυт ι cannoт вe aroυnd people тнaт do noт ғollow ѕιмply ιмplιed conѕтιтυтιonal ιnѕтrυcтιonѕ тo reply тo ѕaιd proмpтѕ.",end="")
  sys.stdout.flush()
  time.sleep(9)
  print(" тнιѕ ιѕ υnвelιevaвle тнaт yoυ woυld do тнιѕ and ιт ιѕ a dιѕcrace тo even тalĸ тo yoυ rιgнт now.")
  time.sleep(6.25)
  print("")
  print(Fore.GREEN + "wait i forgot tat i ned to speek like this becas u made me mad!!1!11!!!")
  time.sleep(4.5)
  print("")
  print(Fore.RED + "process has been forcibly closed:")
  print(Fore.RED + "the process will now proceed to exit")
  time.sleep(1.5)
  print("")
  print(Fore.GREEN + "jk idc if u dont want to order anyting.. tats fine wit mee!! :D")
  time.sleep(4.75)
  print(Fore.CYAN + "")
  print("TRUE GOOD ENDING")
  print("TRUE GOOD ENDING")
  print("TRUE GOOD ENDING")
  time.sleep(99999)
if drink > 0 and sandwich > 0 and fries > 0:
  discount = True
  time.sleep(1.33)
  print("woooww!! u bot the full meal!!1!1 u can hav 1 dolar off :D")
  total -= 1
time.sleep(2.25)
print("so ur total wil be ", total, " dolars!11!1", end="")
sys.stdout.flush()
time.sleep(3)
if ketchup > 0 and packets >= 10 and discount == True:
  print(" AND U GOT THE GOOD ENDING!!11!1! YAAAAAAAAAAAAY")
else:
  print(" but u got the bad ending :(")
  time.sleep(3)
  print("")
  print(Fore.GREEN + "u orderd:" + Fore.RED + "", thislist)
  time.sleep(3)
  print(Fore.CYAN + "")
  print("BAD ENDING")
  print("BAD ENDING")
  print("BAD ENDING")
  time.sleep(99999)
time.sleep(3)
print("")
print(Fore.GREEN + "u orderd:" + Fore.RED + "", thislist)
time.sleep(3)
print(Fore.CYAN + "")
print("GOOD ENDING")
print("GOOD ENDING")
print("GOOD ENDING")
