#1
siyahi = [5, 2, 8, 1]

siyahi.append(10)  
siyahi.remove(2)   

siyahi.sort()      

print(siyahi)




#2
siyahi = [3, 7, 1, 9, 4]

silinmis = siyahi.pop()  

siyahi.reverse()       

print("Silinmiş element:", silinmis)
print("Yeni siyahı:", siyahi)




#3

siyahi = [2, 4, 6, 8]

kopya = siyahi.copy()   

siyahi.append(10)     

print("Orijinal siyahı:", siyahi)
print("Kopya siyahı:", kopya)




#4
siyahi = [1, 3, 5, 3, 7, 3, 9]

say = siyahi.count(3) 

siyahi.remove(3)      

print("3 elementi", say, "dəfə təkrar olunur")
print("Yenilənmiş siyahı:", siyahi)



#5

siyahi = [4, 1, 7]

siyahi.extend([9, 2, 6])  

siyahi.sort(reverse=True) 

print(siyahi)