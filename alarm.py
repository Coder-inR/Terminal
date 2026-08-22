import time as t 
print("ALARM IN PYTHON!")
def help_function():
  print("[T] for timer\n[C] for countdown\nCaution!: Always enter digits in the place of digits! ")
while True:

  inp = input("Input[H for help]: ").lower()
  if not inp: 
    print("Invalid! Enter a right command:\nOR Type [H] for HELP")
  elif inp == "h": 
    help_function()
  elif inp == "t": 
    times = int(input("Enter Time: "))
    if not times: 
      print("Invalid")
    else: 
      for time in range(0, times+1):
        t.sleep(1) 
        print(time)
        if time == times: 
          print("Times UPPPP!")
  elif inp == "c": 
    times = input("Enter time: ")
    for time in range(times+1, 0): 
      t.sleep(1)
      print(time)
      if time == times: 
        print("Time is UP! OVER THE BELL!")
  else: 
    t.sleep(1)
    print(f'We dont know what you mean by "{inp}"...')
    t.sleep(0.7)
    print("Sorry, Feel free to  :)")      


