computer_score=0
user_score=0
tie=0
import time
import random


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number")

print("-------------WELCOME TO ROCK PAPER SCISOR GAME ---------")
while True:
      print("1.Play Game🎮")
      print("2.Show Score ")
      print("3.Exit🏃‍♀️‍➡️")
      choice=get_int("Enter your Choice=")
      match choice:
          
            case 1:
                  
                  i=1
                  times=get_int("How many you times t0 play=")
                  while i<=times:
                      print("Remaining Chance ",times-i+1)
                      print("1.Rock🪨")
                      print("2.Paper📄")
                      print("3.Scissor✂️")
                      print("4.Exit🏃‍♀️‍➡️")

                      user=get_int("Enter user Choice")
                      computer = random.randint(1, 3)
                      i=i+1

                      match user:
                         case 1:
                            print("You chose Rock🪨")
                        
                            if  computer== 1:
                                print("Computer chose Rock🪨")
                            elif computer == 2:
                               print("computer chose Paper📄")
                            elif computer== 3:
                               print("computer chose Scissor✂️")
                            else:
                                print("Invalid Choice")
                   
                            if user==1 and computer==2:
                              print("Computer win")
                              computer_score =computer_score+1
                            elif user==1 and computer==3:
                               print("you win🏆")
                               user_score=user_score+1
                            else:
                                print("tie ")
                                tie+=1
                         case 2:
                            print("You chose paper📄")
                            if  computer== 1:
                                print("Computer chose Rock🪨")
                            elif computer == 2:
                               print("computer chose Paper📄")
                            elif computer== 3:
                               print("computer chose Scissor✂️")
                            else:
                                print("Invalid Choice")
                   
                            if user==2 and computer==1:
                              print("you win🏆")
                              user_score=user_score+1
                            elif user==2 and computer==3:
                               print("Computer win")
                               computer_score=computer_score+1
                            else:
                                print("tie ")
                                tie+=1
                         case 3:
                            print("You chose scissor✂️")
                            if  computer== 1:
                                print("Computer chose Rock🪨")
                            elif computer == 2:
                               print("computer chose Paper📄")
                            elif computer== 3:
                               print("computer chose Scissor✂️")
                            else:
                                print("Invalid Choice")
                   
                            if user==3 and computer==1:
                              print("you win🏆")
                              user_score=user_score+1
                            elif user==3 and computer==2:
                               print("Computer win")
                               computer_score =computer_score+1
                            else:
                                print("tie ")
                                tie+=1
                         case 4:
                              break
                         case __:
                              print("Invalid Case") 
   

            case 2:
              
              print("-------------------------------------------------------")   
              print("\t\t\tScore Board")         
              print("-------------------------------------------------------")
              print("Your Score=",user_score)
              print("Computer Score=",computer_score)
              print("Tie=",tie)

            case 3:

               break
            case __:
                 
                 print("Invalid case")

      cont=input("you want to continue game yes/no ").lower()
      match cont:

          
          case "yes":
               continue
          case "no":
               print("-------------------------------------------------------")   
               print("\t\t\tScore Board")         
               print("-------------------------------------------------------")
               print("Your Score=",user_score)
               print("Computer Score=",computer_score)
               print("Tie=",tie)
               time.sleep(2)           
               break
          case "":
              break