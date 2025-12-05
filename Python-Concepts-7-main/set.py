a = {"a","b",False, 0, True,1}
print(a)

myset = ({"apple", "banana", "cherry"})
print(type(myset))
print(myset)

thisset = {"apple", "banana", "cherry"}
for x in thisset:
    print(x)    
    thisset = {"apple", "banana", "cherry"}
for x in thisset:
    print(x)    



thisset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}
thisset.update(tropical)
print(thisset)

set = {"apple", "banana", "cherry"}
list = ["kiwi", "orange"]
set.update(list)
print(set)

a = {"a","b"}
b = {"a","c"}
a.update(b)
print(a)


set1 = {"apple", "banana", "cherry"}
print(set1)


set = "set()"
print(set)


a = {"a","b"}
a.clear()
print(a)

set1 = {1,2,3}
set2 = {1,2,3}
set3 = set1.union(set2)
print(set3)

