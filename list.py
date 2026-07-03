a = str(input("Enter the task :"))
b = int(input("Time needed to complete the work (In hours): "))
c = int(input("Time spent to complete the work (In hours):"))
if c == b:
    print("Well Done!😄")
if c > b:
    print("You have delayed your work, Make it quick next time!!⚠️")
if c < b:
    print("WOW! Good Job!🎉")
d = b- c
if d>0:
    print("🎉 You saved", d, "hour(s)!")
elif d<0:
    print("⚠️ You took", abs(d), "extra hour(s).")
else :
    print("⏰ Perfect timing!")
