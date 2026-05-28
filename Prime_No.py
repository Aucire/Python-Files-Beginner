number=int(input("INPUT >> "))
for num in range(number+1):
    i=2
    while i<num:
        if num%i == 0:
            #print(f"{num} IS NOT PRIME.")
            break
        i+=1
    else:
        print(f"{num} IS PRIME.")
    
    
    
        
        
    
    
    
       

