kills = int(input("KILLS: "))
deaths = int(input("DEATHS: "))
special = int(input("SPECIALS: "))
winmargin = int(input("WIN MARGIN (Team % minus Opp %): "))
wipeout = int(input("WIPEOUTS: "))
points = int(input("POINTS INKED: "))

kp = (kills * 400)
p = (points * 2)
dp = (deaths * -250)
sp = (special * 100)
wp = (wipeout * 2500)
winp = 500

if winmargin <= 10:
    winp = 500
if winmargin >= 10:
    winp = 600
if winmargin >= 20:
    winp = 700
if winmargin >= 30:
    winp = 800
if winmargin >= 40:
    winp = 1000
if winmargin >= 50:
    winp = 1500
if winmargin >= 60:
    winp = 2000
    
print("KILL POINTS:", kp)
print("DEATH POINTS:", dp)
print("TURF POINTS:", p)
print("SPECIAL POINTS:", sp)
print("WIPEOUT POINTS:", wp)
print("WIN SCALE POINTS:", winp)

total = (kp + dp + sp + wp + winp + p)

print("THIS ROUND EARNED YOU", total, "POINTS!")