numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

new_numbers = [x**2 for x in numbers]
print(new_numbers)

num = [3, 6, 9, 12, 15, 18, 21, 24]

new_num = [x for x in num if x%2==0]
print(new_num)
