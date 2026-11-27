names=["Анна","Борис", "Вера", "Глеб"]
grades=[5,3,4,2]
results=[]

for names, grades in zip(names,grades):
    if grades>=4:
        results.append(names)
print(results)