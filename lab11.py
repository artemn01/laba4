a = [1,2,3,4,5]
b = [4,5,6,7,8]

#способ а
result_a = [x for x in a if x in b]
print(f'способ а: {result_a}')

#способ б
result_b = list(set(a) & set(b))
print(f'Способ б: {result_b}')