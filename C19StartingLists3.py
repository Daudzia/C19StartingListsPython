l = [1,6,8,4,3,0,5,9]
print("Original list:",l)

count = 0

for i in l:
    count += i

avg = count/len(l)

print("Sum = ",count)
print ("Average = ",avg)

l.sort()

print("Smallest element is:", l[0])
print("Largest element is:",l[-1])