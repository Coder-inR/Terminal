import time
time.sleep(0.5)
print("--- © GmailXD™ ---")
time.sleep(0.3)
print("All rights reserved")
time.sleep(0.4)
print("Powered by Wincell Technologies Inc.")
time.sleep(0.5)

while True: 
  inp = input("Want to create a Gmail Account?\nYes[Y] or No[N]: ").lower()
  if inp == "y":
    Type = input("Enter Type of Mail?[Business(B) or Personal(P)]: ").lower() 
    if Type == "b" or Type == "business": 
      lpart = input("Enter local part: ").lower()
      Dpart = input("Enter domain part(Exclude .com) ").lower()
      if Dpart.endswith(".com"):
        print("creating...")
        time.sleep(1.5) 
        print(f"\n{lpart}@{Dpart}\n\n")
        break
      elif not Dpart.endswith(".com"): 
        print("creating...")
        time.sleep(1.5)
        print(f"\n{lpart}@{Dpart}.com\n\n")
        break
    elif Type == "p" or Type == "personal":
      part = input("Enter name: ")
      part2 = input("Enter last name:  ")
      print("creating...")
      time.sleep(1.5)
      print(f"\n{part}{part2}@gmail.com\n\n")
  elif inp == "n": 
    print("Command Exiting...")
    time.sleep(3)
    print("GOODbye!")
    break