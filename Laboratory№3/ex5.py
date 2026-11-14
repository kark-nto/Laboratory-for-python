parametr=('«Python в инженерных задачах»', '15.10.2026', 'аудитория 204')
applications=[102, 117, 131, 145, 156, 160]
regApplications={102, 117, 131, 145}
dict={
    102:"Анна Орлова",
    117:"Иван Петров",
    131:"Меллстрой Меллстройность",
    145:"Магомед Абушников",
    156:"Паша Техник",
    160:"Пепе ШнелиВатафа"
}
print(f'Параметры конференции: {parametr[0]}, {parametr[1]}, {parametr[2]}')
print(f'Заявки в порядке поступления: {', '.join(map(str, applications))}')
print(f'Зарегистрированные участники: {', '.join(map(str, sorted(regApplications)))}')

new_application=180
applications.append(new_application)
dict[new_application]="Магнус Карлсен"

id_application=160

print()
print(f'После добавления заявки: {', '.join(map(str, applications))}')
print(f'Участник {id_application} зарегистрирован:{'да' if id_application in regApplications else 'нет'}')
print(f'ФИО участника {id_application}: {dict[160]}')