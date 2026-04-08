#create a set of integer type
SID={201,301,401,501,601,701,801}
print("studentID:",SID)

#string type
v_letter={"a","e","i","o","u"}
print("vowel letter:",v_letter)

#mixed data type
mixed_set={"hello",501,-2,"bye"}
print("set of mixed data set:",mixed_set)

#add element
set1={10,20,30,40,50}
set1.add(60)
print(set1)

#update set
company1={"google","amazon","infont","flipcart"}
company2={"apple","vivo","redmi","samsung"}
company1.update(company2)
print(company1)

#remove element
language={"java","python","se","os","c++"}
print(language)
language.discard("c++")
print(language)

set1=set()
set2=set()
for i in range(0,6):
    set1.add(i)
    for i in range(3,8):
        set2.add(i)
        print("set1 is:",set1)
        print("set2 is:",set2)

#convert list set
list1=[1,2,3,4,5,6,7,8,9,1,10]
s=set(list1)
print(s)