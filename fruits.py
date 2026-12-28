fruits=["Apple", "Banana","Grapes","Orange"]
print(fruits)
print(type(fruits))
#here we access diiferent fruits at different location
print(fruits[0])
print(fruits[2])
#remember indexing of list start from 0
#here we add one more in list
fruits.append("Mango")
print(fruits)
#here we remove one fruit from list
fruits.remove("Orange")
print(fruits)
#here we replace fruit 
fruits[0]="peach"
print(fruits)
print(len(fruits))
