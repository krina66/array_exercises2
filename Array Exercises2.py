# Array Exercises.

array = [12,45,23,67,89,2,34]
max_index = array.index(max(array))
min_index = array.index(min(array))
print("Array:",array)
print("Index Of Maximum Value:",max_index)
print("Index Of Minimum Value:",min_index)


array = [1,2,3,4,5]
sum = []
total = 0
for num in array:
    total += num
    sum.append(total)
print("Array:",array)    
print("sum:",sum)


from collections import Counter

array = [4,5,6,4,5,4,7,6,8,8,8,5]
frequency = Counter(array)

print("Array:",array)
print("Unique Elements And Their Frequency:")
for key,value in frequency.items():
    print(f"{key}:{value}")


array = [3,5,9,12,14,18,20,21]
divisible_by_3 =[x for  x in  array if x % 3 == 0]

print("Array:",array)    
print("Numbers Divisible By 3:",divisible_by_3)


n = int(input("Enter The Value Of N:"))
Fibonacci = [0,1]
for i in range(2,n):
    next_num = Fibonacci[i-1]+Fibonacci[i-2]
    Fibonacci.append(next_num)
    print("First",n,"Fibonacci numbers:",Fibonacci[:n])


















