# loops in Python
# while loop

# count = 1
# while count <= 5:
    
#  print("hello")
# count += 1

i = 5
while i < 6:
    print(i)
    i -= 5
    
    
    
    # break and continue 
    
    i = 1
    while i <= 10:
        if(i%2 == 0):
            i += 1
            continue
        print(i)
        i += 1
        
        
    i = 1 
    while i <= 10:
        if(i%2 != 0):
            i += 1
            continue
        print(i)
        i += 1
        
        
# for loops in python         

vegetable = ["carrot", "potato", "onion", "tomato"]
for item in vegetable:
    print(item) 
     
     
     
tup = (1,2,3,6,4,7,5,7)
for num in tup:
    print(num)
    
    
str = "nilesh"
for char in str:
    print(char)
if (char == "l"):
    print("l is present")
else:
    print("end")