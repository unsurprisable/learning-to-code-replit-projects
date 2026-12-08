
import cmath
import math
import time
import sys
import random
import fractions


def ff(f):
    return ('%.0f' % f) if f.is_integer() else ('%f' % f).rstrip('0').rstrip('.')

def perfsq(n):  
    factors = [1]
    i, x = 0, 3
    while factors[-1]+x <= n:
        factors.append(factors[i]+x) 
        i += 1 
        x = 2*i+3
    return factors

def simplifyrad(n):
    if n < 0:
        return 1.0, 1.0, None
    if math.sqrt(n).is_integer():
        return 1.0, int(math.sqrt(n)), f"{ff(n)}"

    l = [i for i in perfsq(n/2) if n%i==0 and i>1] 
    if len(l)==0:
        return 1.0, float(n), (f"√{ff(n)}")
    else:
        sra = float(math.sqrt(max(l))) 
        srb = float(n/max(l))
        simplified = f"{ff(sra)}√{ff(srb)}"

    return sra, srb, simplified
         







# Area of a Rectangle


def area1():

    print("\n\nHi! To get started, please give the length and width of the rectangle:")

    length = float(input("Length: "))
    width = float(input("Width: "))

    area = length * width

    print(f"\nYou inputted: {length} for the length and {width} for the width.")



    while True:
        confirm = input("Is this correct? ('y' or 'n'): ")

        if confirm == "y":
            break
        elif confirm == "n":
            print("In that case, let's try this again. Please run this code again to retry.\n")
            sys.exit()
        else:
            print("Sorry, I did not understand that. Please respond with 'y' or 'n'.\n")



    print("Great! Here is the area for your rectangle:\n")
    time.sleep(.5)

    print(f"{length} x {width} = {area}")









# Simple Calculator


def calc2():
    print("\n\nThis will calculate everything you need with your two inputted numbers!")

    calc1 = float(input("Please choose your first number: "))
    calc2 = float(input("Please choose your second number: "))

    result = str(f" {calc1} + {calc2} = {calc1 + calc2}\n {calc1} - {calc2} = {calc1 - calc2}\n {calc1} * {calc2} = {calc1 * calc2}\n {calc1} / {calc2} = {calc1 / calc2}\n")

    print(result)








# Guess the Number


def guess3():

    print("\n\nI couldn't do the Caesar Cipher, so instead I'm doing this...")
    time.sleep(1)

    guessthenumber = random.randint(1, 100)

    print("I have generated a random number between 1-100. Can you guess it?\n")

    guess = int(input("What is your guess?: "))

    while True:
        if guess > guessthenumber:
                
            if guess - 10 > guessthenumber:

                if guess - 50 > guessthenumber:
                    print("YIKES! WAYYYY TOO HIGH!")

                else:
                    print("Yikes!! Way too high!")  
                
            else:
                print("Yikes! Too high!")


        elif guess < guessthenumber:

            if guess + 10 < guessthenumber:

                if guess + 50 < guessthenumber:
                    print("YOUCH! WAYYY TOO LOW!")

                else:
                    print("Youch!! Way too low!")

            else:
                print("Youch! Too low!")


        elif guess == guessthenumber:
            print(f"Eureka! You got it! The number was {guessthenumber}.")
            time.sleep(2)
            break

        time.sleep(1)
        guess = int(input("\nWhat is your new guess?: "))









# Greetings


def greetings4():

    print("\n\n\nHello World!\n\n")










# Rock Paper Scissors



def rps5():

    pscore = 0
    cscore = 0


    print("\nWelcome, user, to ROCK, PAPER, SCISSORS!")
    time.sleep(1.5)

    print("\nYour options are:")
    time.sleep(.75)

    print("\nROCK")
    time.sleep(.5)

    print("PAPER")
    time.sleep(.5)

    print("SCISSORS")
    time.sleep(.5)


    if True:

        while True:

            computer_options = ["ROCK", "PAPER", "SCISSORS"]

            computer_choice = random.choice(computer_options)
            rpschoice = str.upper(input("\nSo what do you think is the right choice? (please type out the full name): "))

            if rpschoice not in ["ROCK", "PAPER", "SCISSORS"]:

                print("\nSorry, I didn't get that. Please type the full name of your choice.\n\n")
                time.sleep(1)

                continue

            if True:

                if rpschoice == "ROCK":

                    if computer_choice == "PAPER":

                        cscore = cscore + 1

                    elif computer_choice == "SCISSORS":

                        pscore = pscore + 1

                elif rpschoice == "PAPER":

                    if computer_choice == "ROCK":

                        pscore = pscore + 1

                    elif computer_choice == "SCISSORS":

                        cscore = cscore + 1

                elif rpschoice == "SCISSORS":

                    if computer_choice == "PAPER":

                        pscore = pscore + 1

                    elif computer_choice == "ROCK":

                        cscore = cscore + 1

            
            print("\nRock, ", end="", flush=True)
            time.sleep(.75)

            print("Paper, ", end="", flush=True)
            time.sleep(.75)

            print("Scissors, ", end="", flush=True)
            time.sleep(.75)

            print("CHUTE!", end="", flush=True)
            time.sleep(.75)

            print(f"\n\n---------------------------------------------------------" + 
                  f"\n                         {pscore} -- {cscore}"
                  f"\n\n           (You) - {rpschoice}   vs   {computer_choice} - (Opponent)" + 
                  f"\n\n---------------------------------------------------------\n")
            time.sleep(1.25)


            if rpschoice == computer_choice:

                print("Looks like a draw... NO POINTS!")

            else:

                if rpschoice == "ROCK":

                    if computer_choice == "PAPER":
                        print("Paper beats Rock... ONE POINT TO OPPONENT!")


                    else:
                        print("Rock beats Scissors... ONE POINT TO YOU!")


                if rpschoice == "PAPER":

                    if computer_choice == "ROCK":
                        print("Paper beats Rock... ONE POINT TO YOU!")


                    else:
                        print("Scissors beats Paper... ONE POINT TO OPPENENT!")


                if rpschoice == "SCISSORS":

                    if computer_choice == "ROCK":
                        print("Rock beats Scissors... ONE POINT TO OPPONENT!")


                    else:
                        print("Scissors beats Paper... ONE POINT TO YOU!")



            if cscore == 3:
                print(f"\nUh oh... looks like you lost {pscore} - {cscore}..\n")
                time.sleep(2)
                break

            elif pscore == 3:
                print(f"\nYippie! You won {pscore} - {cscore}!\n")
                time.sleep(2)
                break

            time.sleep(1.5)








# Hangman


def hang6():
    print("Not done yet")













# Quadratic Calculator


def quad7():
  
    print("\nThis worked before and then somehow broke. Not sure what happened, but it is now innaccurate.\n")
    print("\nax² + bx + c\n")

    speed = float(input("What speed do you want the steps to be? (#'s only): "))
    time.sleep(.5)

    while True:


        while True:
            a = float(input("\nPlease input 'a': "))
            
            if a == 0:
                print("\nSorry, 'a' cannot equal 0 in a quadratic equation.\n\n")
                time.sleep(speed)
            else:
                break

        b = float(input("Please input 'b': "))
        c = float(input("Please input 'c': "))

        cb = f" - {ff(b * -1)}x" if b < 0 else "" if b == 0 else f" + {ff(b)}x"
        cc = f" - {ff(c * -1)}" if c < 0 else "" if c == 0 else f" + {ff(c)}" if cb != "" else f" + {ff(c)}"

        confirm = str(input(f"\nWe will be solving {ff(a)}x²{cb}{cc}, correct? (y/n): "))

        while confirm != "y" and confirm != "n":
            confirm = str(input(f"Sorry, what was that? (y/n): "))

        if confirm == "n":
            continue


        # Calculation

        nb = float(b * -1)
        sb = float(b ** 2)
        nfac = float(4 * a * c)
        cnfac = f"- {ff(nfac)}" if nfac > 0 else f"+ {ff(nfac * -1)}"
        ta = float(a * 2)

        dsc = float(sb - nfac)
        if dsc < 0:
            dscC = float(dsc * -1)
            j = "j"
        else:
            dscC = float(dsc)
            j = ""

        if dsc > 0:
            nr = 2
        elif dsc == 0:
            nr = 1
        elif dsc < 0:
            nr = 0

        
        sra, srb, simplified = simplifyrad(dscC)
        if math.sqrt(dscC).is_integer():
          dscS = f"{ff(math.sqrt(dscC))}"
        else:
          dscS = simplified
        if dscS == "0":
          dscS = ""

        FrO = fractions.Fraction(round(sra), round(ta))
        gcd = math.gcd(FrO.numerator, FrO.denominator)
        rO = fractions.Fraction(FrO.numerator // gcd, FrO.denominator // gcd)


        FrS = fractions.Fraction(round(nb), round(ta))
        gcd = math.gcd(FrS.numerator, FrS.denominator)
        rS = fractions.Fraction(FrS.numerator // gcd, FrS.denominator // gcd)

        rT_i = f"{rS} + {rO}(√{srb}{j})" if rO > 0 else f"{rS} - {rO * -1}(√{srb}{j})"
        rT_ii = f"{rS} - {rO}(√{srb}{j})" if rO > 0 else f"{rS} + {rO * -1}(√{srb}{j})"

        ## End Calculation


        zero_check = [a, b, c, nb, sb, nfac, ta, dscC, sra, srb]
        for i in range(len(zero_check)):
            zero_check[i] = float(zero_check[i])
            if zero_check[i] == 0.0:
                zero_check[i] = ""
            else:
                zero_check[i] = ff(zero_check[i])

        a, b, c, nb, sb, nfac, ta, dscC, sra, srb = zero_check

        

        print("\n\n\nThe quadratic formula is:\nx = [-b ± √(b² - 4ac)] / 2a")
        time.sleep(speed)

        print(f"\nFirst off, we will skip a few steps; your discriminant is: {ff(dsc)}")
        time.sleep(speed / 1.5)
        
        if nr == 2:
            print("This means you have TWO real roots.")

        elif nr ==1:
            print("This means you have ONE unique real root.")

        elif nr == 0:
            print("This means you have TWO IMAGINARY roots.")
        time.sleep(speed)

        print(f"\nBack to the beginning, you have: \nx = [-({b}) ± √(({b})² - 4({a})({c})] / 2({a})")
        time.sleep(speed)

        print(f"\nWhich simplifies to: \nx = [{nb} ± √({sb} {cnfac})] / {ta}")
        time.sleep(speed)

        print(f"\nNow, you get: \nx = ({nb} ± √{dscC}{j}) / {ta}")
        time.sleep(speed)

        print(f"\nSimplify the radical, and you get: \nx = ({nb} ± {dscS}{j}) / {ta}")
        time.sleep(speed)

        if nr == 2 or nr == 0:
            print(f"\nFinally, we can seperate the roots: \nx₁ = ({nb} + {dscS}{j}) / {ta} \nx₂ = ({nb} - {dscS}{j}) / {ta}")
            time.sleep(speed)

            print(f"\nThats it! Your answer is: \nx₁ = {rT_i} \nx₂ = {rT_ii}")
            time.sleep(speed)

        if nr == 1:
            print(f"\nFinally, we can seperate the roots! You only have one, though: \nx₁ = {nb} / {ta}")
            time.sleep(speed)

            print(f"\nThis makes it easy! Your answer is: \nx₁ = {rS}")
            time.sleep(speed)

        time.sleep(speed * 3)
        break








        










    




                    


            




while True: 
    print("\n--- Menu ---")
    print("1. Area of a Rectangle")
    print("2. Simple Calculator")
    print("3. Guess the Number Game")
    print("4. Greetings")
    print("5. Rock Paper Scissors")
    print("6. Hangman")
    print("7. Quadratic Formula")
    print("8. Quit\n")

    choice = int(input("Enter your choice: "))















    if choice == 1:

        area1()

    elif choice == 2:
        
        calc2()

    elif choice == 3:
        
        guess3()

    elif choice == 4:

        greetings4()

    elif choice == 5:

        rps5()

    elif choice == 6:

        hang6()

    elif choice == 7:

        quad7()

    elif choice == 8:

        print("\nOkay, bye!\n")
        break

    else:
        print("Invalid choice, try again.")
