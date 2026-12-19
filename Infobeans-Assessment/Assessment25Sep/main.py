from String_operation.substring import substring


while True:


  print("========= MENU ==========")
  
  print("1 . Print All Substrings")
  print("2. Minimum Size Subarray Sum")
  print("3. Exit")
  choice=int(input("Enter your choice;"))
  match choice:
    case 1:
      s=input("Enter the string:")
      substring(s)
    case 2:
      n=int(input("Enter the number of elements"))
      l=[]
      print("Enter the E")
      for i in range(n):
        l.append(int(input()))
    case 3:
      print("Exit")