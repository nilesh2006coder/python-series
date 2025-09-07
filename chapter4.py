# Dictionary in python/

info = {
    
    "name": "nilesh",
    "age": 19,
    "marks": 96.5,
    "learning": "python", 
    "subjects": ["python", "c++", "java",],
   "topics": ("dictionary", "sets",),
}
print(info["name"])
print(info["age"])
print(info["marks"])
print(info["learning"])
print(info["subjects"])


# dictionary methods
# mydict.keys() return all keys
# mydict.values() return all values
# mydict.items() return all items in (key, value) pair
# mydict.update() update or add new key value pair
# mydict.get() return value of given key


student = {
    "name": "nilesh",
    "subjects": {
        "phy": 96,
        "chem": 95,
        "maths": 97,
    }
}

print(student["subjects"]["maths"])
print(student.keys())
print(student.values())
print(student.items())


# sets in python

collection = {1,2,3,4,5, "hello", "world"}

print(collection)
print(type(collection))
print(len(collection))


# method of sets
# myset.add() add new element
# myset.remove() remove element
# myset.clear() remove all elements
# myset.pop() remove random element
# myset.union() return union of two sets
# myset.intersection() return intersection of two sets

collection = set()
collection.add(1)
collection.add(2)
collection.remove(1)
collection.clear()

print(collection)

set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}

print(set1.union(set2))
print(set1.intersection(set2))



