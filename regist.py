import time
time.sleep(0.5)
print("--- © Wincel XD™ ---")
time.sleep(0.3)
print("All rights reserved")
time.sleep(0.4)
print("Powered by Wincell Technologies Inc.")
time.sleep(0.5)
print("Use showDB to show registered datas \nC to close")
time.sleep(0.6)


# FIX 1: Move the list outside the loop so it does not clear every time 
db = []
orgpass = "1234"
attempts = 0
Mship = input("Enter Membership ID: ")
while True: 
  
  inp = input("Input: ")
  if not inp.lower(): 
    print("Empty database can't be saved")
  elif inp.lower() != "showdb" and inp.lower() != "c": 
    db.append(inp)
    attempts += 1
    print(f"{inp} is registered Temporarily")
  elif inp.lower() == "showdb": 
    
    while True: 
      passw = input("Password(to access database): ")
      print("E to exit database showDB")
      if not db: 
        print("Database is Empty! Nothind to show SO :) ")
        break
      elif passw == orgpass:
        print("Loading...")
        time.sleep(3.5) 
        print(f"{db} \n are your registered Datas")
        break
      
      elif passw.lower() == "e": 
        print("Cancelling Password...")
        time.sleep(3.5) 
        print("Cancelled.")
        break
      else: 
        print("Password is Invalid \n Retry")
  elif inp.lower() == "c": 
    time.sleep(0.2)
    print("--- © Wincel XD™ ---")
    time.sleep(0.7)
    print("All rights reserved")
    time.sleep(0.3)
    print("Powered by Wincell Technologies Inc.")
    time.sleep(0.4)
    print("Anaylysing Data's...")
    time.sleep(0.6)
    print("Processing...")
    time.sleep(1.5)
    print("Working on a file...")
    time.sleep(0.7)
    print("Accepting Commands...")
    time.sleep(1.8)
    print("Closing...")
    time.sleep(1)
    print("Closed.")
    time.sleep(10)
    break

  if attempts >= 7 and Mship != "1234": 
    print("Storage Over, Membership required for higher attempts...")
    break

    
  

