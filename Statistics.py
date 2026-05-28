prices = [10,10,30,40,20,80,60,20,70,20,80,90]
price = sorted(prices)
total=0
bigg=0
small=prices[0]
for item in prices:
    total = total+item
    if item >= bigg:
        bigg=item
    if item <= small:
        small=item

print(f'Total is; {total}, Biggest; {bigg}, Smallest; {small}')

price = sorted(prices)
length = len(price)
if length%2 != 0:
    mid = int(abs(length/2))
    print(mid)
    midian =price[mid]
    print(f'Midian No. is; {midian}')
else:
    mid = int((length/2)-1)
    mid2 = int(mid+1)
    print(f'Midian No. is; {round((price[mid]+prices[mid2])/2,4)}')
print(f'Mean is; {round(total/length,4)}')

num = sorted(prices)
ln = int(len(num))
new = sorted(num)
print(new)
m=0
for i in range(ln):
    cnt = new.count(new[i])
    if new[i]==new[i-1]:
        continue

    #print(f'{new[i]} has appeared {cnt}')
    if cnt>=m:
        md = new[i]
        m=cnt
print(f'Largest Count is {m} times')
print(f'Mode is {md}')





    
    

        


   
