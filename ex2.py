grade=[2, 3, 3, 5, 5, 4, 5, 2, 3, 4]
pupils=['Баир', 'Баин', 'Баян', 'Бэлик', 'Бальчин', 'Бальжин', 'Бэлэгто', 'Сарюна', 'Соелма', 'Сэлмэг']
for pupils, grade in zip(pupils, grade):
    print(f"{pupils}:{grade}")