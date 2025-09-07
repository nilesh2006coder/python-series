# lists and tuples/
# lists in python

marks = [98,90,56,76,87,79,85,67]
print(marks)
print(type(marks))
print(marks[0])
print(marks[3])
print(marks[5])

student = ["karan",21.87,75,"rewa"]
student[0] = "nilesh"
print(student)


# list slicing

marks = [98,90,56,76,87,79,85,67]
print(marks[0:5])


# list methods
# list =[2,1,3,]
# list.append(4) add element at the end [2,1,3,4]
# lists.sort() sort the list [1,2,3,4]
# lists.reverse() reverse the list [4,3,2,1]
# list.insert(2,5) insert 5 at index 2 [2,1,5,3,4]
# list.remove(3) remove 3 from the list [2,1,5,4]
# list.pop() removes last element from the list [2,1,5]

list = [4,9,12]
list.append(7)
print(list)

list.sort()
print(list)

list.reverse()
print(list)

list.insert(2,5)
print(list)

list.remove(4)
print(list)

list.pop(2)
print(list)



# Tuples in python

tup = (1,5,2,6)
print(type(tup))
print(tup[0])
print(tup[1])


# tuples method
# tup.count(5) counts the number of 5 in the tuple
# tup.index(6) gives the index of 6 in the tuple

tup = (1,5,2,6,5,7,5)
print(tup.count(5))

print(tup.index(5))
