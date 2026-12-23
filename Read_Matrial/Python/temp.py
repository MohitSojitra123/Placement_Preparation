list1=[10,20,30]
list2=list1

print (list1)  # [10, 20, 30]
print(list2) # [10, 20, 30]

list1.append(40)
list2.append(50)

print (list1)   # [10, 20, 30, 40, 50]
print(list2) # [10, 20, 30, 40, 50]


s1="Mohit1"
s2=s1

print(s1)
print(s2)

s1="Rohit1"

print(s1)
print(s2)

x = "G"
def outer():
    x = "E"
    def inner():
        global x
        x = "M"
    inner()
    return x

print(outer(), x)
