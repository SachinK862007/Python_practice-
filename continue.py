for i in range(1, 101):
    #if i % 3 == 0 or i % 5 == 0:         #devisable by 3 or 5 will not be printed 
    if i % 3 == 0 and i % 5 ==0:          #devisable by both 3 and 5 will not be printed 
        continue
    print(i)

print("Good to go!")


for i in range(1,101):
    if i % 2 != 0:
        pass
    else:
        print(i)
print("Good to go!")