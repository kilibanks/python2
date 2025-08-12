my_list= []
print("this is an empty list ....")
# appending elements to the empty list.
my_list.append(10) 
my_list.append(20) 
my_list.append(30) 
my_list.append(40) 
print("new list: ",my_list)
#inserting a value at second position of the list
my_list.insert(1, 15)
print("inserted list: ", my_list)
#extending a list
extended_list=[50,60,70]
my_list.extend(extended_list)
print("newly extended list: ", my_list)
#poped list
my_list.pop(-1)
print("poped list: ", my_list)
#sorting the list in ascending order
my_list.sort()
print("ascending list: ",my_list)
#returning index of an item
my_list.index(30)
print("index of the value 30: ", my_list.index)