import sys

BuryatPupils={'pupils1':'Bair','pupils2':'Balchin','pupils3':'Soel','pupils4':'Erdem'}
iKnowMyBrother='pupils2'
print(f"It's my brother {BuryatPupils.get(iKnowMyBrother)}")

n=1000
data_list=[i for i in range(n)]
data_tuple=tuple(data_list)
data_set=set(data_list)
data_dict={i: str(i) for i in range(n)}

print(f'Размер списка: {sys.getsizeof(data_list)} байт')
print(f'Размер кортежа: {sys.getsizeof(data_tuple)} байт')
print(f'Размер множества: {sys.getsizeof(data_set)} байт')
print(f'Размер словаря: {sys.getsizeof(data_dict)} байт')
