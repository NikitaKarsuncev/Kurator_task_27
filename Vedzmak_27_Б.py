from math import *
f = open("/home/nikitakarsuncev/Documents/python_project/27_Ведьмак_Б.txt")
f.readline()
my_coord = list(map(float, f.readline().replace(",", ".").split()))
points = [list(map(float, z.replace(",", ".").split())) for z in f]
stal_places = [[] for _ in range(4)]
#epsilon = 1 # Минимальное расстояние между 2 шахтами чтобы они были в 1 месторождении
# Считали данные и создали переменные, необходимые для работы
for x, y in points:
    if x < 1.5 and y > 2:
        stal_places[0].append([x, y])
    if x > 1 and y > 0:
        stal_places[1].append([x, y])
    if x > 1 and y < 0:
        stal_places[2].append([x, y])
    if x < 1 and y < 2:
        stal_places[3].append([x, y])
#Разбили шахты на месторождения(stal_places)
print(len(stal_places[3]))
stal_place_heart = [[] for _ in range(len(stal_places))]# Сердца месторождений
for i in range(len(stal_places)):
    min_sum_dist = 1000*100
    for p2 in stal_places[i]:
        sum_dist = 0
        for p3 in stal_places[i]:
            sum_dist += dist(p2, p3)
        if sum_dist < min_sum_dist:
            min_sum_dist = sum_dist
            stal_place_heart[i] = p2
#Обнаружили все сердца месторождений(stal_place_heart)
way = [[my_coord, 0]]#Маршрут, первая запись - координаты пункта, в котором мы находимся, а вторая - дистанция до этого пункта
stal_place_heart.insert(0, my_coord)#Добавляем координату местонахождения в начало, чтобы с нее начать
for w in way:
    now_change = [[], 100**100]#Переменая, в которую мы запишем координаты и дистанцию до ближайшего пункта
    if len(stal_place_heart) > 0:#Что мы прошли не все пункты
        stal_place_heart.remove(w[0])#Удаляем пункт в котором находимся
        for w1 in stal_place_heart:
            if dist(w[0], w1) < now_change[1]:
                now_change = [w1, dist(w[0], w1)]
    else:
        now_change = [my_coord, dist(w[0], my_coord)]
    if now_change != [[], 100**100]:#Если мы изменяли выбор с шаблоны, то только тогда записываем в путь
        way.append(now_change)
print(int(sum([z[1] for z in way])* 10000))
