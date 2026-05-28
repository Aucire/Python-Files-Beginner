matrix = [
    [2,3,4],
    [4,5,6],
    [7,8,9]
]
num = 5  

for r in range(len(matrix)):
    for c in range(len(matrix[r])):
        if matrix[r][c] == num:
            print(f'{num} is at index[{r}][{c}]')     
           
matrix = [2,4,6,3,5,7,2] 
fst = 0    
ln = int(len(matrix))  
for r in range(ln):
    #print(r)
    #print(matrix[r])
    add= fst + matrix[r]
    
    if add ==  9:
        print(f"The Pair is {fst} and {matrix[r]}")
    fst = matrix[r]
 
print(f"THE PAIRS ARE;")
matrix = [4,5,6]
for i in range(len(matrix)):
    for x in range(len(matrix)):
        result = matrix[i]+matrix[x]
        #print(result)
        if result == 10:
            print(f'{matrix[i]} and {matrix[x]}')

           
print("TIC TAC TOE CHECKER.")        
board = [
    ['x','x','0'],
    ['x','x','0'],
    ['x','x','0']
] 
  
for row in board:
    if row[0] == row[1] == row[2]:
        if row[0] == '0':
            print("THE O's WON THE GAME")
        elif row[0] == 'x':
            print("THE X's WON THE GAME")
    else:
        print("THE GAME ENDED IN A DRAW.")
        continue




    
            
                