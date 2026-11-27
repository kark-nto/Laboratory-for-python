grade=['Good', 'Not Bad', 'Bad','Not Bad', 'Good','Bad','Good',]
index1=1

print('Использование без функции enumerate()')
for value in grade:
    print(f"Index: {index1}, Value: {value}")
    index1+=1

print("-----------------------------")

print('Использование с функцией enumerate()')
for index, value in enumerate(grade):
    print(f"Index: {index}, Value: {value}")