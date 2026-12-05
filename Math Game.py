score = 0
import random
while True:
   print(                    " LETS START THE GAME ☺️  "                     )
   print("1. Addition")
   print("2. subtraction")
   print("3. Multiply")
   print("4. division")
   print("5. Modulus")
   print("6. EXIT")
   ch=input("ente the choice(1 to 6)")
   if(ch=="6"):
      print("calculaor is closing")
      break
   elif ch not in['1','2','3','4','5']:
      print("invalid choice")
      continue
   n1=float(random.randint(1,500))
   n2=float(random.randint(1,1000))
   print("first no.:-",n1)
   print("second no,:",n2)
   if ch =="1":
       result = n1+n2
   elif ch=="2":
      result = n1-n2
   elif ch=="3":
      result = n1*n2
   elif ch=="4":
      if(n2==0):
        print("Error cannot divide by zero")
      else:
        result = n1//n2
   elif ch=="5":
        if(n2==0):
            print("Error cannot divide by zero")
        else:
          result = n1%n2
   g=float(input("enter your answer"))
   if(g==result):
       print( result,"you won ✨")
       score=score+10
       print("your score ✨",score)
   else:
       print(result,"you loose")
   p=input("want to play again yes or no")
   if(p=="yes"):
       print("game is started")
       continue
   else:
       print("game is closed")
       break
