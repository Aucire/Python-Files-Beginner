matrix =[
    [2,3,8],
    [4,5,9]
]
print(matrix)


for row in matrix:
    for x in row:
        print(x)

food = [
    ["kale","skuma","cabbage"],
    ['apple','mango','lime'],
    ['chicken','fish','turkey']

]

for row in food:
    for i in row:
        print(i,end=' ')
    print('')

x = [1,2,3]
y = [4,5,6]
z = [7,8,9]
t = ['*',0,'#']
z = [x,y,z,t]
for row in z:
    for q in row:
        print(f"{q}  " ,end='')
    print()