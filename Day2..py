# f1 = open("intro.txt","r")
# intro = f1.readlines()
# print(intro)
# intros = []
# for i in intro:
#     if i.endswith("\n") or i.startswith("\n"):
        
#         intros.append(i.replace('\n'," "))
# print("result")
# print(intros)
# f1.close()


f2 = open("intro.txt", "r") 
read = f2.read()
print(read)
f1= open ("Intro.txt",'w')
writes = f1.write(read)
f1.close()

f2.close()


print("done")
f3 =  open("Intro.txt","r")
reads = f3.read()
print(reads)    