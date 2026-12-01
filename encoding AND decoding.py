a=input("Do u want to code or decode???")
lst=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
if (a=="code"):
  b=input("Enter the phrase to be coded")
  l=b.split()
  for i in l:
    if (len(i)<3):
        print(i[::-1],end=" ")
      
    else:
      j=list(i)
      x=j.pop(0)
      j.append(x)
      import random 
      _1=random.choice(lst)
      _2=random.choice(lst)
      _3=random.choice(lst)
      _4=random.choice(lst)
      _5=random.choice(lst)
      _6=random.choice(lst)
      j.insert(0,_1)
      j.insert(1,_2)
      j.insert(2,_3)
      j.append(_4)
      j.append(_5)
      j.append(_6)
      word="".join(j)
      print(word,end=" ")
else:
   b=input("Enter the phrase to be coded")
   l=b.split()
   for i in l:
     if (len(i)<3):
       print(i[::-1],end=" ")
     else:
       j=list(i)
       k=list()
       k.append(j[-4])
       for i in range(3,len(j)-4):
         k.append(j[i])
       word="".join(k) 
       print(word,end=" ")
