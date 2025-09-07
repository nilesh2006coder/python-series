str1 = ("this is a string.\nwe are crreating in a python")
print(str1)


# concatenation

str1 = "hello"
str2 = "world"
print(str1 + str2)


# length of string

str1 = "hello"
len1 = len(str1)
print(len1)

str2 = "world"
len2 = len(str2)
print(len2)


final_str = (str1 + " " + str2)
print (final_str)
print(len(final_str)) 


# indexing

str1 = "hello_world"
ch = str1[2]
print(ch)

str2 = "nilesh"
print(str2[0])



# slicing
# str[starting_index:ending_index]

str = "hello world"
print(str[1:5])
print(str[ : 5])
print(str[6:])



# str functions

# str.endswith("any word") # returns true if string ends with given word 
# str.startswith("any word") # returns true if string starts with given word
# str.count("any word") # returns count of given word in string
# str.find("any word") # returns index of first occurrence of given word in string
# str.capitalize() # capitalizes first letter of string
# str.replace("old word", "new word") # replaces old word with new word in string


str = "i am stuudying python from apna college"
print(str.endswith("ege"))

print(str.capitalize())

print(str.replace("O" , "a"))

print(str.count("a"))

print(str.find("apna"))



# conditional statements
# if=elif=else(syntax)

# if(condition):
# statement 1
# elif(condition):
# statement 2
# else:
# statement N


age = 24
if(age>=18):
    print("you can vote")
    print("you can drive")
    
    light = ("pink")
    
    if(light == "green"):
        print("go")
    elif(light == "yellow"):
        print("slow down")
    else:
        print("light is broken")
              


marks = input("enter student marks")

if (marks >= '90'):
    print("grade A")
elif (marks >= '80'):
    print("grade B")    
elif (marks >= '70'):
    print("grade C")
elif (marks >= '60'):
    print("grade D")
else:
    print("fail")

 
