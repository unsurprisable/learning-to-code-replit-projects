# Startup
import time as t, sys
from colorama import Fore  

stage = 0
total = 0
antiloop = False
case = 0
casetype = "None"
specs = 0
spectype = "None"
psu = 0
psutype = "None"
acssry = 0
acssrytype = "None"
endwhile = 0
orange = False
orangeloop = False
no = 0



# Quick Info
  # Instructions
print(Fore.MAGENTA + "To select between choices, simply type 1, 2, 3, etc..\n")

  # Quick Mode
print("Type Q to enable Quick Mode (not recommended) | Type anything else to keep it disabled: ", end="")
enablequick = input("")
if enablequick == "Q" or enablequick == "q":
  quick = True
else:
  quick = False
  
if not quick:
  t.sleep(.5)






# ----------------------- Main Game ----------------------------
while stage == 0:
  print(Fore.LIGHTCYAN_EX + "\n\nWelcome to Storeg! My lovely customer, would you enjoy partaking in the act of constructing a STOREG PCCCCC™®? ")
  if not quick:
    sys.stdout.flush()
    t.sleep(7)
  print("They are also known as Super Technical, 𝘢𝘯𝘥 Orange, Rediculously Electronic Gaming Personal C-C-C-C-Computers ", end="")
  if not quick:
    sys.stdout.flush()
    t.sleep(5.75)
  print("(the C's make it more dramatic..", end="")
  if not quick:
    sys.stdout.flush()
    t.sleep(2)
  print("Also I don't know why they are orange...)")
  if not quick:
    t.sleep (2)
  
  print(Fore.CYAN + "(1) Of course! I LOVE those things!! / (2) No thanks, I was just looking for the pizza rolls.. : ", end="")
  ans = input(Fore.CYAN + "")

  # Random Answer
  if ans != "1" and ans != "2":
    print(Fore.GREEN + "\ncan u not just folow the instrucshins?\n")
    continue
  
  # Answer 1: Yes
  if ans == "1":
    print(Fore.LIGHTCYAN_EX + "\nPerfect! Let us get star... ", end="")
    if not quick:
      sys.stdout.flush()
      t.sleep(1.25)
      
    print(Fore.LIGHTYELLOW_EX + " POW! ")
    if not quick:
      t.sleep(2.5)
      
    print(Fore.GREEN + "sory i dont know who tat was.. ", end="")
    if not quick:
      sys.stdout.flush()
      t.sleep(2.5)
    stage = 1
      
  # Answer 2: No
    # But Why Ending
  if ans == "2":
    stage = 8
    break
    

# Intro Choice 2: Want to build a PC? Green --------------------------- # Start
while stage == 1:
  print("anyway u wanna build a pc rite?")
  if not quick:
    sys.stdout.flush()
    t.sleep(2)
      
  ans = input(Fore.LIGHTGREEN_EX + "(1) Uhhh... yeah..? / (2) Heck no, not anymore!: ")

  # Random Answer
  if ans != "1" and ans != "2":
    print(Fore.GREEN + "\ncan u not just folow the instrucshins?\n")
    continue

  # Answer 1: Yes
  if ans == "1":
    print(Fore.GREEN + "\nperfect!1!")

  # Answer 2: No
  if ans == "2":
    print(Fore.GREEN + "\nwell to bad becaus i alredy nocked tat guy out.,,")
  stage = 2



# PC Choice 1: Case -------------------------------------------------- # Start
while stage == 2:
  if not quick:
    sys.stdout.flush()
    t.sleep(1.75)
  print(Fore.GREEN + "so we wil start wit the case for ur STOREG PCCCCC™®. we hav a big selecshin of cases!1 here is our ful list :D")

  if not quick:
    t.sleep(3)
  print(Fore.LIGHTYELLOW_EX + "\n------------------------")
  print("| (1) Original   $ 125 |")
  print("| (2) Blood Red  $ 125 |")
  print("| (3) Mandarin   $ 100 |")
  print("| (4) Navel      $ 80  |")
  print("| (5) Cutie      $ 60  |")
  print("| (6) Peel?      $ 1   |")
  print("------------------------")
    
  if not quick:
    t.sleep(3)
  ans = input(Fore.GREEN + "\nwat u want? " + Fore.LIGHTGREEN_EX)

  # Random Answer
  if ans != "1" and ans != "2" and ans != "3" and ans != "4" and ans != "5" and ans != "6":
    print(Fore.GREEN + "\ncan u not just folow the instrucshins?\n")
    continue
  
  # Answer 1: Original
  if ans == "1":
    case = 125
    total += case
    print(Fore.GREEN + "gud choic, i lov that one!11!! tat wil cost" + Fore.RED, case, Fore.GREEN + "dolars!11!")
    casetype = "Original"

  # Answer 2: Blood Red
  if ans == "2":
    case = 125
    total += case
    print(Fore.GREEN + "i dont like tis one as much as the orignal.,,.., tat wil cost" + Fore.RED, case, Fore.GREEN + "dolars!11!")
    casetype = "Blood Red"

   # Answer 3: Mandrin
  if ans == "3":
    case = 100
    total += case
    print(Fore.GREEN + "stil prety good.,.. tat wil cost" + Fore.RED, case,  Fore.GREEN + "dolars!11!")
    casetype = "Mandrin"

  # Answer 4: Tangerine
  if ans == "4":
    case = 80
    total += case
    print(Fore.GREEN + "tis one sucks.,.,. tat wil cost" + Fore.RED, case, Fore.GREEN + "dolars.,.,..")
    casetype = "Tangerine"

  # Answer 5: Cutie
  if ans == "5":
    case = 60
    total += 60
    print(Fore.GREEN + "u want a smal pc?/?? ok tat wil cost" + Fore.RED, case, Fore.GREEN + "dolars!11!")
    casetype = "Cutie"

  # Answer 6: Peel (special)
  if ans == "6":
    orange = True
    casetype = "Peel ?"
    case = 1
    total += case
    print(Fore.GREEN + "wher did tis even come from?/??", end="")
    
    while endwhile < 7:  # Loops to 7
      if not quick:                               
        sys.stdout.flush()
        t.sleep(.75)
      print(".", end="")
      endwhile += 1
    endwhile = 0
    
    if not quick:
      sys.stdout.flush()
      t.sleep(2.25)
    print("i gues tat wil cost" + Fore.RED, case, Fore.GREEN + "dolar.,..,")
  stage = 3



# PC CHOICE 2: Specs ------------------------------------------------- # Case
while stage == 3:
  if not quick:
    sys.stdout.flush()
    t.sleep(3)
  print(Fore.GREEN + "\nalrite now its' time for the specks")
  if not quick:
    t.sleep(2.5)
  print("tese choics r more generic, but tey are stil good optins!1!1")

  if not quick:
    t.sleep(2.75)
    
  # Normal Path
  if not orange:
    print(Fore.LIGHTYELLOW_EX + "\n-----------------------------")
    print(Fore.LIGHTYELLOW_EX + "| (1) Very High-End  $ 2000 |")
    print(Fore.LIGHTYELLOW_EX + "| (2) Good High-End  $ 1500 |")
    print(Fore.LIGHTYELLOW_EX + "| (3) Decent Mid-End $ 1100 |")
    print(Fore.LIGHTYELLOW_EX + "| (4) Cheap Low-End  $ 750  |")
    print(Fore.LIGHTYELLOW_EX + "| (5) trash garbag   $ 250  |")
    print(Fore.LIGHTYELLOW_EX + "-----------------------------")
          
  # Orange?   
  elif orange:
    print(Fore.LIGHTYELLOW_EX + "\n------------------------")
    print(Fore.LIGHTYELLOW_EX + "| (1) Slices?      $ 1 |")
    print(Fore.LIGHTYELLOW_EX + "| (2) Slices?      $ 1 |")
    print(Fore.LIGHTYELLOW_EX + "| (3) Slices?      $ 1 |")
    print(Fore.LIGHTYELLOW_EX + "| (4) Slices?      $ 1 |")
    print(Fore.LIGHTYELLOW_EX + "| (5) Slices?      $ 1 |")
    print(Fore.LIGHTYELLOW_EX + "------------------------")

  if not quick:
    t.sleep(1.5)
  ans = input(Fore.GREEN + "\nso wich one u wan't?/??: " +  Fore.LIGHTGREEN_EX)

  # Normal Path
  if not orange:

    # Random Answer
    if ans != "1" and ans != "2" and ans != "3" and ans != "4" and ans != "5":
      print(Fore.GREEN + "\ncan u not just folow the instrucshins?\n")
      continue

    # Answer 1: Very High End
    if ans == "1":
      specs = 2000
      total += specs
      print(Fore.GREEN + "wow!1! tat will b" + Fore.RED, specs, Fore.GREEN + "dolars!11!")
      spectype = "Very High End"

    # Answer 2: Good High End
    if ans == "2":
      specs = 1500
      total += specs
      print(Fore.GREEN + "alrighttt!1! tat will b" + Fore.RED, specs, Fore.GREEN + "dolars!11!")
      spectype = "Good High End"
      

    # Answer 3: Decent Mid-End
    if ans == "3":
      specs = 1100
      total += specs
      print(Fore.GREEN + "niice!1! tat will b" + Fore.RED, specs, Fore.GREEN + "dolars!11!")
      spectype = "Decent Mid-End"

    # Answer 4: Cheap Low-End
    if ans == "4":
      specs = 750
      total += specs
      print(Fore.GREEN + "ok i gues.,. tat will b" + Fore.RED, specs, Fore.GREEN + "dolars!11!")
      spectype = "Cheap Low-End"

    # Answer 5: trash garbag
    if ans == "5":
      specs = 250
      total += specs
      print(Fore.GREEN + "y would u do that..,.,. wel tat will b" + Fore.RED, specs, Fore.GREEN + "dolars.,.")
      spectype = "trash garbag"

  # Orange Path
  if orange:

    # Random Answer
    if ans != "1" and ans != "2" and ans != "3" and ans != "4" and ans != "5":
      print(Fore.GREEN + "\ncan u not just folow the instrucshins?\n")
      continue

    # Orange Answer
    if ans == "1" or ans == "2" or ans == "3" or ans == "4" or ans == "5":
      specs = 1
      total += specs
      print(Fore.GREEN + "why r all of tem slices??/?", end="")
      
      while endwhile < 5:  # Loops to 5
        if not quick:                               
          sys.stdout.flush()
          t.sleep(.75)
        print(".", end="")
        endwhile += 1
      endwhile = 0

      if not quick:
        sys.stdout.flush()
        t.sleep(2)
      print(Fore.GREEN + "ok wel tat wil be" + Fore.RED + " 1" + Fore.GREEN + " dolar then!!1!")
      spectype = "Slices ?"

  stage = 4
      
    

    

     # Specs
while stage == 4:
  if not quick:
    sys.stdout.flush()
    t.sleep(3)
  print(Fore.GREEN + "\nnow the power suply!11! the power suply is an very iportant part of the STOREG PCCCCC™®?")
  if not quick:
    sys.stdout.flush()
    t.sleep(3.5)
  print("we do'nt have many optins for tis one.,.")
  if not quick:
    sys.stdout.flush()
    t.sleep(2)

  # Normal Path
  if not orange:
    print(Fore.LIGHTYELLOW_EX + "\n-------------------------------")
    print(Fore.LIGHTYELLOW_EX + "| (1) Storeg PSUUUUU™® $ 100  |")
    print(Fore.LIGHTYELLOW_EX + "| (2) idk.....         $ 2.75 |")
    print(Fore.LIGHTYELLOW_EX + "-------------------------------")

  # Orange Path
  if orange:
    print(Fore.LIGHTYELLOW_EX + "\n-------------------------")
    print(Fore.LIGHTYELLOW_EX + "| (1) Sugar?        $ 1 |")
    print(Fore.LIGHTYELLOW_EX + "| (2) Sugar?        $ 1 |")
    print(Fore.LIGHTYELLOW_EX + "-------------------------")

  if not quick:
    sys.stdout.flush()
    t.sleep(2)
  ans = input(Fore.GREEN + "\n wats u thiking? " + Fore.LIGHTGREEN_EX)

  # Normal Path
  if not orange:

    # Random Answer
    if ans != "1" and ans != "2":
      print(Fore.GREEN + "\ncan u not just folow the instrucshins?\n")
      continue

    # Answer 1: Storeg PSUUUUU™®
    if ans == "1":
      psu = 100
      total += psu
      print(Fore.GREEN + "very gud choic!11!! tat wil cost u" + Fore.RED, psu, Fore.GREEN + "dolars!11!")
      psutype = "Storeg PSUUUUU™®"

    # Answer 2: idk....
    if ans == "2":
      psu = 2.75
      total += psu
      print(Fore.GREEN + "why would u do that??/??")
      if not quick:
        t.sleep (3)
      print("wat is ur motiv??//?")
      if not quick:
        t.sleep(3)
      print("i just dont understan..,.", end="")
      if not quick:
        sys.stdout.flush()
        t.sleep(3)
      print("ok tat wil be" + Fore.RED, psu, Fore.GREEN + "dolars!11! :D")
      psutype = "idk.... (why?)"

  # Orange
  if orange:

    # Random Answer
    if ans != "1" and ans != "2":
      print(Fore.GREEN + "\ncan u not just folow the instrucshins?\n")
      continue

    # Answer Orange: Sugar
    if ans == "1" or ans == "2":
      psu = 1
      total += psu
      print(Fore.GREEN + "wat is hapening??/?/", end="")
      
      while endwhile < 4:  # Loops to 4
        if not quick:                               
          sys.stdout.flush()
          t.sleep(.75)
        print(".", end="")
        endwhile += 1
      endwhile = 0
      if not quick:
        sys.stdout.flush()
        t.sleep(3)
        
      print("wel tat is" + Fore.RED, psu, Fore.GREEN + "dolar.,..,")
      psutype = "Sugar ?"
    
  stage = 5
 # PSU
while stage == 5:
  if not quick:
    sys.stdout.flush()
    t.sleep(3)
  print(Fore.GREEN + "\nlast one!11!! wat types of extra acessorys would u lik?/?")
  if not quick:
    t.sleep(2)

  # Normal Path
  if not orange:
    
    print(Fore.LIGHTYELLOW_EX + "\n----------------------------")
    print(Fore.LIGHTYELLOW_EX + "| (1) RGB Strips      $ 10 |")
    print(Fore.LIGHTYELLOW_EX + "| (2) RGB Neon Strips $ 18 |")
    print(Fore.LIGHTYELLOW_EX + "| (3) RGB Fans (Set)  $ 45 |")
    print(Fore.LIGHTYELLOW_EX + "| (4) None                 |")
    print(Fore.LIGHTYELLOW_EX + "----------------------------")

  # Orange Path
  if orange:
    
    print(Fore.LIGHTYELLOW_EX + "\n-------------------------------")
    print(Fore.LIGHTYELLOW_EX + "| (1) Red-Yellow Pigment? $ 1 |")
    print(Fore.LIGHTYELLOW_EX + "| (2) Red-Yellow Pigment? $ 1 |")
    print(Fore.LIGHTYELLOW_EX + "| (3) Red-Yellow Pigment? $ 1 |")
    print(Fore.LIGHTYELLOW_EX + "| (4) Red-Yellow Pigment? $ 1 |")
    print(Fore.LIGHTYELLOW_EX + "-------------------------------")

  if not quick:
    sys.stdout.flush()
    t.sleep(1.75)
  ans = input(Fore.GREEN + "any sound gud? " + Fore.LIGHTGREEN_EX)

  # Normal Path
  if not orange:
    
    # Random Answer
    if ans != "1" and ans != "2" and ans != "3" and ans != "4":
      print(Fore.GREEN + "\ncan u not just folow the instrucshins?\n")
      continue

    # Answer 1: RGB Strips
    if ans == "1":
      acssry = 10
      total += acssry
      print(Fore.GREEN + "RGB :D   tat wil be" + Fore.RED, acssry, Fore.GREEN + "dolars!1!!")
      acssrytype = "RGB Strips"
      
    # Answer 2: RGB Neon Strips
    if ans == "2":
      acssry = 18
      total += acssry
      print(Fore.GREEN + "RGB :D   tat wil be" + Fore.RED, acssry, Fore.GREEN + "dolars!1!!")
      acssrytype = "RGB Neon Strips"
      
    # Answer 3: RGB Fans (Set)
    if ans == "3":
      acssry = 45
      total += acssry
      print(Fore.GREEN + "RGB :D   tat wil be" + Fore.RED, acssry, Fore.GREEN + "dolars!1!!")
      acssrytype = "RGB Fans (Set)"
      
    # Answer 4: None
    if ans == "4":
      print(Fore.GREEN + "awww no rgb :(   i gues tat wil be" + Fore.RED + " FREEE " + Fore.GREEN + "!1!!1")

  # Orange
  if orange:
      
    # Random Answer
    if ans != "1" and ans != "2" and ans != "3" and ans != "4":
      print(Fore.GREEN + "\ncan u not just folow the instrucshins?\n")
      continue

    # Orange Answer: Red-Yellow Pigment
    if ans == "1" or ans == "2" or ans == "3" or ans == "4":
      acssry = 1
      total += acssry
      print(Fore.GREEN + "wat even is a pigment?//?/", end = "")
      
      while endwhile < 3:  # Loops to 3
        if not quick:                               
          sys.stdout.flush()
          t.sleep(.75)
        print(".", end="")
        endwhile += 1
      endwhile = 0
      if not quick:
        sys.stdout.flush()
        t.sleep(3)

      print(Fore.GREEN + "wel tat wil also be" + Fore.RED, acssry, Fore.GREEN + "dolar..,.,")
      acssrytype = "Red-Yellow Pigment ?"

  stage = 6
 # Accessories
while stage == 6: 
  if not quick:
    t.sleep(2.5)
  print(Fore.LIGHTYELLOW_EX + "\n---------------------------------------\n")

  if not quick:
    t.sleep(1.5)
  print(Fore.GREEN + "congrajutilations, you finishd bilding ur STOREG PCCCCC™®!1!!!11!!!1 :D :O :D :O :D :O")

  if not quick:
    t.sleep(5)
  print("lets see wat u ordered!1! :D")

  if not quick:
    t.sleep(3)
  print(Fore.LIGHTYELLOW_EX + "\nYou Ordered:")

  if not quick:
    t.sleep(1.5)
    
  if not orange:
    print("1x", casetype, "Case")
  elif orange:
    print("1x", casetype)
  if not quick:
    t.sleep(1.5)

  if not orange:    
    print("1x", spectype, "Specs")
  elif orange:
    print("1x", spectype)
    
  if not quick:
    t.sleep(1.5)
  print("1x", psutype)
  if not quick:
    t.sleep(1.5)
  print("1x", acssrytype)

  if not quick:
    t.sleep(1.5)
  print("\nThat Will Be:", end="")
  if not quick:
    sys.stdout.flush()
    t.sleep(2)
  print(" $", total)
  
  # Orange Ending
  if orange:
    stage = 7
    break
    
  # Normal Ending
  if not quick:
    t.sleep(3)
  print(Fore.GREEN + "\nyay!!11  ur done bilding ur STOREG PCCCCC™®!!11  im proud of u :D")

  if not quick:
    t.sleep(5)
  print(Fore.CYAN + "\nBORING ENDING")
  print(Fore.CYAN + "BORING ENDING")
  print(Fore.CYAN + "BORING ENDING")
  stage = -1



while stage == 7:
  if not quick:
    t.sleep(2)
  print(Fore.GREEN + "\nwhy r those parts even optuins?/?? tey dont hav anyting to do wit a STOREG PCCCCC™®..,.,.")
  if not quick:
    t.sleep(4.33)
  print("wat do u tink??/")

  ans = input(Fore.LIGHTGREEN_EX + "(1) idk... /" + Fore.LIGHTYELLOW_EX + " (2) idk...:")

  # Random Answer
  if ans != "1" and ans != "2":
    print(Fore.GREEN + "\ncan u not just folow the instrucshins?\n")
    continue

  # Answer 1: Loop until they choose correct one
  if ans == "1":
    orangeloop = True

    while orangeloop:
      print(Fore.GREEN + "\nhmmm", end="")
      while endwhile < 10:  # Loops to 10
        if not quick:                               
          sys.stdout.flush()
          t.sleep(.75)
        print(".", end="")
        endwhile += 1
      endwhile = 0
      if not quick:
        sys.stdout.flush()
        t.sleep(3)
      ans = input(Fore.GREEN + "\nwat u think now?/?" + Fore.LIGHTGREEN_EX + "\n(1) idk... /" + Fore.LIGHTYELLOW_EX + " (2) idk...:")

      # Random Answer
      if ans != "1" and ans != "2":
        continue

      # Answer 1: Loop
      if ans == "1":
        continue

      # Answer 2: End Loop
      if ans == "2":
        orangeloop = False
        break

  # Answer 2:
  if ans == "2":
    print(Fore.GREEN + "\nhmmm", end="")
    while endwhile < 10:  # Loops to 10
      if not quick:                               
        sys.stdout.flush()
        t.sleep(.75)
      print(".", end="")
      endwhile += 1
    endwhile = 0
    if not quick:
      sys.stdout.flush()
      t.sleep(3)

    print("OH!!1!")
    if not quick:
      t.sleep(1.5)
      
    print("it looks lik a", end="")
    while endwhile < 3:  # Loops to 3
      if not quick:                               
        sys.stdout.flush()
        t.sleep(.75)
      print(".", end="")
      endwhile += 1
    endwhile = 0

    print(Fore.LIGHTYELLOW_EX + "ORANGE!!1!1!")
    if not quick:
      t.sleep(2)

    print("\n\n                  ██████████████                  \n              ████████▒▒▒▒▒▒██▒▒████              \n          ████▒▒▒▒██▒▒██████▒▒▒▒▒▒▒▒████          \n        ██▒▒▒▒▒▒██▒▒▒▒██▒▒▒▒░░░░▒▒▒▒▒▒▒▒██        \n      ██▒▒▒▒▒▒██▒▒▒▒██▒▒░░░░░░░░░░░░▒▒▒▒▒▒██      \n    ██▒▒▒▒░░░░▒▒████▒▒░░░░░░░░░░░░░░░░░░▒▒▒▒██    \n    ██▒▒▒▒░░░░░░▒▒▒▒░░░░░░░░░░░░░░░░░░░░▒▒▒▒██    \n  ██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██  \n  ██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██  \n██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██\n██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██\n██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██\n██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██\n██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██\n██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██\n██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██\n  ██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██  \n  ██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██  \n    ██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██    \n    ██▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒██    \n      ██▒▒▒▒▒▒░░░░░░░░░░░░░░░░░░░░░░▒▒▒▒▒▒██      \n        ██▒▒▒▒▒▒▒▒░░░░░░░░░░░░░░▒▒▒▒▒▒▒▒██        \n          ████▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒████          \n              ████▒▒▒▒▒▒▒▒▒▒▒▒▒▒████              \n                  ██████████████                  \n")

    if not quick:
      t.sleep(6)
    print(Fore.GREEN + "\nw", end="")\

    while endwhile < 3:  # Loops to 3
      if not quick:                               
        sys.stdout.flush()
        t.sleep(.15)
      print("o", end="")
      endwhile += 1
    endwhile = 0
    
    while endwhile < 15:  # Loops to 15
      if not quick:                               
        sys.stdout.flush()
        t.sleep(.15)
      print("a", end="")
      endwhile += 1
    endwhile = 0

    while endwhile < 3:  # Loops to 3
      if not quick:                               
        sys.stdout.flush()
        t.sleep(.15)
      print("h", end="")
      endwhile += 1
    endwhile = 0

    while endwhile < 5:  # Loops to 5
      if not quick:                               
        sys.stdout.flush()
        t.sleep(.75)
      print(".", end="")
      endwhile += 1
    endwhile = 0

    if not quick:
      sys.stdout.flush()
      t.sleep(1)
    print("tats a big orang!1!1!")

    if not quick:
      t.sleep(5)
    print(Fore.CYAN + "\nORANGE ENDING")
    print(Fore.CYAN + "ORANGE ENDING")
    print(Fore.CYAN + "ORANGE ENDING")
    stage = -1




while stage == 8:


  
  if not quick:
    t.sleep(1)
  ans = input(Fore.LIGHTCYAN_EX + "\nWait, then why go into this store, hm?" + Fore.CYAN + "\n(-) because im dumb...: ")
    
  if ans != "abcdefg":
    no += 1
  if ans == "abcdefg":
    no += 1


  
  if not quick:
    t.sleep(1)
  ans = input(Fore.LIGHTCYAN_EX + "\nYeah, and why do you think the pizza rolls would be here?" + Fore.CYAN + "\n(-) because im dumb...: ")
    
  if ans != "abcdefg":
    no += 1
  if ans == "abcdefg":
    no += 1


  
  if not quick:
    t.sleep(1)
  ans = input(Fore.LIGHTCYAN_EX + "\nOk, so then why are you even talking to me still?" + Fore.CYAN + "\n(-) because im dumb...: ")
    
  if ans != "abcdefg":
    no += 1
  if ans == "abcdefg":
    no += 1


  
  if not quick:
    t.sleep(1)
  ans = input(Fore.LIGHTCYAN_EX + "\nWhy have you wasted my time?" + Fore.CYAN + "\n(-) because im dumb...: ")
    
  if ans != "abcdefg":
    no += 1
  if ans == "abcdefg":
    no += 1

  
  if not quick:
    t.sleep(1)
  ans = input(Fore.LIGHTCYAN_EX + "\nThen why haven't you left yet?" + Fore.CYAN + "\n(-) because im dumb...: ")
    
  if ans != "abcdefg":
    no += 1
  if ans == "abcdefg":
    no += 1


  
  if not quick:
    t.sleep(1)
  ans = input(Fore.LIGHTCYAN_EX + "\nYou don't even know where the door is huh? Why do you think that is?" + Fore.CYAN + "\n(-) because im dumb...: ")
  

  
  if not quick:
    t.sleep(1)
  ans = input(Fore.LIGHTCYAN_EX + "\nYou can't even say anything else can you? Why is that?" + Fore.CYAN + "\n(-) because im dumb...: ")
    
  if ans != "abcdefg":
    no += 1
  if ans == "abcdefg":
    no += 1
    
  if ans != "abcdefg":
    no += 1
  if ans == "abcdefg":
    no += 1
    

  
  if not quick:
    t.sleep(2)
  print(Fore.LIGHTCYAN_EX + "\nAlright, that's enough. ", end="")
  if not quick:
    sys.stdout.flush()
    t.sleep(1)
  print("GET OUT.\n")

  if not quick:
    t.sleep(3.5)
  print(Fore.CYAN + "YOU ARE DUMB ENDING")
  print(Fore.CYAN + "YOU ARE DUMB ENDING")
  print(Fore.CYAN + "YOU ARE DUMB ENDING")
  stage = -1
  
