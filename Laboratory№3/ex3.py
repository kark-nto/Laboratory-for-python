import timeit

for n in (1_000, 10_000, 100_000):
    List= [str(i) for i in range(n)]
    Set=set(List)

    result1=timeit.timeit("'1' in List",globals=globals(), number=1000000)
    result2=timeit.timeit("'0' in List",globals=globals(), number=1000000)
    result3=timeit.timeit("'1' in Set",globals=globals(), number=1000000)
    result4=timeit.timeit("'0' in Set",globals=globals(), number=1000000)

    print(f'Время в списке на кол. эл-т {n}. Есть:{result1}     Нету:{result2}')
    print(f'Время в множестве на кол. эл-т {n} : Есть{result3}      Нету:{result4}')

