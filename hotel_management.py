import os
import platform
import mysql.connector
import getpass
import datetime
global z
global p
#mysql connection
db_password = getpass.getpass("Enter MySQL password: ")
mydb = mysql.connector.connect(user='root', password=db_password, host='localhost',
 database='hotel')
mycursor=mydb.cursor()

#taking customer info
def info():
  L=[]
  name=input("enter name:")
  L.append(name)
  addr=input("enter address:")
  L.append(addr)
  indate=input("enter check in date:")
  L.append(indate)
  outdate=input("enter check out date:")
  L.append(outdate)
  cust=(L)
  sql="insert into cinfo(cname,addr,indate,outdate)values(%s,%s,%s,%s)"
  mycursor.execute(sql,cust)
  mydb.commit()


  #choosing room type
def roomchoice():
  print("choose room type available : Enter 1 for yes :")
  ch=int(input("enter your choice:"))
  if ch==1:
      sql="select * from chooseroom"
      mycursor.execute(sql)
      rows=mycursor.fetchall()
      for x in rows:
        print(x)
#calculating room rent
def Rrent():
    global p
    print ("We have the following rooms available:-")
    print ("1. ROOM A-->₹1000 per night\-")
    print ("2. ROOM B-->₹2000 per night\-")
    print ("3. ROOM C-->₹3000 per night\-")
    print ("4. ROOM D-->₹4000 per night\-")
    x=int(input("Enter Your Choice Please -"))
    n=int(input("For How Many Nights Did You Stay:"))
    if(x==1):
       print ("you choose room A")
       p=1000*n
    elif (x==2):
       print ("you choose room B")
       p=2000*n
    elif (x==3):
       print ("you choose room C")
       p=3000*n
    elif (x==4):
       print ("you choose room D")
       p=4000*n
    else:
       print ("please choose a room")
    print ("your room rent is = ₹",p,"\n")
    return p
#menu
def menu():
  print("see the menu available : Enter 1 for yes :")
  ch=int(input("enter your choice:"))
  if ch==1:
      sql="select * from restaurent"
      mycursor.execute(sql)
      rows=mycursor.fetchall()
      for x in rows:
        print(x)
#placing order from menu
def order():
  global s
  print("see the menu available : Enter 1 for yes :")
  ch=int(input("enter your choice:"))
  if ch==1:
      sql="select * from restaurent"
      mycursor.execute(sql)
      rows=mycursor.fetchall()
      for x in rows:
        print(x)
 
  print("place an order from above list")
  d=int(input("enter your choice:"))
  if(d==1):
     print("you have ordered coffee")
     a=int(input("enter quantity"))
     s=10*a
     print("your amount for coffee is :₹",s,"\n")
  elif(d==2):
     print("you have ordered tea")
     a=int(input("enter quantity"))
     s=10*a
     print("your amount for tea is :₹",s,"\n")
  elif(d==3):
     print("you have ordered colddrink")
     a=int(input("enter quantity"))
     s=20*a
     print("your amount for colddrink is :₹",s,"\n")
  elif(d==4):
     print("you have ordered samosa")
     a=int(input("enter quantity"))
     s=10*a
     print("your amount for samosa is :₹",s,"\n")
  elif(d==5):
     print("you have ordered sandwich")
     a=int(input("enter quantity"))
     s=50*a
     print("your amount for sandwich is :₹",s,"\n")
  elif(d==6):
     print("you have ordered dhokla")
     a=int(input("enter quantity"))
     s=30*a
     print("your amount for dhokla is :₹",s,"\n")
  elif(d==7):
     print("you have ordered kachori")
     a=int(input("enter quantity"))
     s=10*a
     print("your amount for kachori is :₹",s,"\n")
  elif(d==8):
     print("you have ordered milk")
     a=int(input("enter quantity"))
     s=20*a
     print("your amount for milk is :₹",s,"\n")
  elif(d==9):
     print("you have ordered noodles")
     a=int(input("enter quantity"))
     s=50*a
     print("your amount for noodles is :₹",s,"\n")
  elif(d==10):
     print("you have ordered pasta")
     a=int(input("enter quantity"))
     s=50*a
     print("your amount for pasta is :₹",s,"\n")
  else:
     print("please enter your choice from the menu")

#bill for sports
def sportbill():
  global z
  print("which game would you like to play?")
  print("1. bowling -₹250/hr")
  print("2. table tennis -₹200/hr")
  print("3. swimming -₹300/hr")
  game=int(input("Enter What Game You Want To Play(1/2/3): "))
  hour=int(input("Enter No Of Hours You Want To Play : "))
  if game==1:
    print("YOU HAVE SELECTED TO PLAY : bowling")
    z= hour * 250
  elif game==2:
    print("YOU HAVE SELECTED TO PLAY : table tennis")
    z= hour * 200
  elif game==3:
    print("YOU HAVE SELECTED TO PLAY : Swimming")
    z= hour * 300
  else:
    print("Sorry ,May Be You Are Giving Me Wrong Input, Please Try Again !!! ")
  print ("your sports bill is = ₹",z,"\n")
  return z
#totalbill
def viewbill():
  a=input("enter customer name:")
  print("customer name :",a,"\n")
  print("sports bill:")
  print("₹",z)
  print("restaurent bill:")
  print("₹",s)
  print("room rent")
  print("₹",p)
  print("total bill")
  print("₹",z+s+p)
  #options for all activities
def Menuset():
  print("**********************************************************************************")
  print("                          HOTEL MANAGEMENT SYSTEM                                 ")
  print("**********************************************************************************")
  print("enter 1 : To enter customer data")
  print("enter 2 : To view roomtype")
  print("enter 3 : for calculating room bill")
  print("enter 4 : for viewing restaurent menu")
  print("enter 5 : for restaurent bill")
  print("enter 6 : for sports menu/bill")
  print("enter 7 : for complete bill")
  print("enter 8 : for exit:")
  try:
    userinput=(print("please select an above option"))
  except ValueError:
    exit("\n hi thats not a number")
 
  userinput=int(input("enter your choice"))
  if(userinput==1):
    info()
  elif(userinput==2):
    roomchoice()
  elif(userinput==3):
    Rrent()
  elif(userinput==4):
    menu()
  elif(userinput==5):
    order()
  elif(userinput==6):
    sportbill()
  elif(userinput==7):
    viewbill()
  elif(userinput==8):
    quit()
  else:
    print("enter correct choice")
Menuset()
def runagain():
  runagn=input("\n want to run again y/n:")
  while(runagn.lower()=='y'):
   if(platform.system()=="windows"):
      print(os.system('cls'))
   else:
      print(os.system('clear'))
   Menuset()
   runagn=input("\n want to run again y/n:")
runagain()


















      

  
