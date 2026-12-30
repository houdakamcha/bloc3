total =0
for n in range(1,4) :
    total = total + n
    print("tour : ",n,"total",total)
#---------------------------------------
n = 1
while n <= 3 :
    n = n + 1
print("n a la sortie :",n)
#---------------------------------------
for n in range(1,10):
    if n == 4 :
        continue
    if n == 8 :
        break
    print(n)
#--------------------------------------------
while True :
    mot = input(" taper un mot :")
    if mot =="stop" :
       break
print("boucle termine")