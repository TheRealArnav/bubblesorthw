list = ["kiwi", "apple", "date", "banana", "pie"]




x = len(list)

def bubblesort(l,n):
    if n ==1:
        #print(l) 
        return l
    
    else:
        for j in range(n-1):
            if len(l[j]) > len(l[j+1]):
                t = l[j+1]
                l[j+1] = l[j]
                l[j] = t
        
        return bubblesort(l,n-1)




print(bubblesort(list,x))