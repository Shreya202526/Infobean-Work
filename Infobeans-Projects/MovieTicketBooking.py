total=0
sita=0
house=0
rrr=0
bahu=0
taq=0
while True:                                              
    print("1.Menu")
    print("2.Exit")
    print("3 billing")
    choice=int(input("Enter your Choice:"))
    match choice:
         case 1:
              while True:
                   print("1.Bollywood")  
                   print("2.Tollywood")
                   print("3.Back")
                   option=int(input("Enter your Option"))
                   match option:
                          case 1:
                              while True:
                                print("1.SeetaRamam")  
                                print("2.Housefull4")
                                print("3.Back")
                                x=int(input("Enter your choice"))
                                match x:
                                     case 1:
                                          while True:
                                               y=input("purchase ticket yes or no")
                                               match y:
                                                    case "yes":
                                                         print("Ticket price  200rs ")
                                                         n=int(input("Enter the number of ticket"))
                                                         sita+=n
                                                         total+=n*200
                                                         print("total bill : ",total)

                                                    case "no":
                                                         break
                                     case 2: 
                                           while True:
                                               y=input("purachase ticket yes or no")
                                               match y:
                                                    case "yes":
                                                         print("Ticket price  200rs ")
                                                         n=int(input("Enter the number of ticket"))
                                                         house+=n
                                                         total+=n*200
                                                         print("total bill : ",total)

                                                    case "no":
                                                         break     
                                                               
                                               
                                     case 3:                                           
                                         
                                         break     
                          case 2:   
                               while True:
                                print("1.RRR")  
                                print("2.Bahubali")
                                print("3.Back")
                                x=int(input("Enter your choice"))
                                match x:
                                     case 1:
                                          while True:
                                               y=input("purchase ticket yes or no")
                                               match y:
                                                    case "yes":
                                                         print("Ticket price  200rs ")
                                                         n=int(input("Enter the number of ticket"))
                                                         rrr+=n
                                                         total+=n*200
                                                         print("total bill : ",total)

                                                    case "no":
                                                         break
                                     case 2: 
                                           while True:
                                               y=input("purachase ticket yes or no")
                                               match y:
                                                    case "yes":
                                                         print("Ticket price  200rs ")
                                                         n=int(input("Enter the number of ticket"))
                                                         bahu+=n
                                                         total+=n*200
                                                         print("total bill : ",total)

                                                    case "no":
                                                         break     
                                                               
                                               
                                     case 3:                                           
                                         
                                           break                         
                          case 3:
                                 break                

         case 2:
              break
                                          
         case 3: 
                 if(sita>0):
                      print("total sita ticket",sita)                            
                      
                 if(house>0):
                      print("total house full ticket",house)                            
                 if(rrr>0):
                      print("total rrr ticket",rrr)                            
                 if(bahu>0):
                      print("total bahu ticket",bahu)                            

                 print("total bill ",total)  
                 
                                  
                                       
                             

