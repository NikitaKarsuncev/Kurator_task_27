from math import *
f = open("/home/nikitakarsuncev/Documents/python_project/Во_Все_Тяжкие_27_Б.txt")
f.readline()
my_coord = list(map(float, f.readline().replace(",", ".").split()))
points = [list(map(float, z.replace(",", ".").split())) for z in f]
region = [[] for _ in range(3)]
epsilon = 1 # Минимальное расстояние между 2 аптеками чтобы они были в 1 районе
# Считали данные и создали переменные, необходимые для работы
for x, y in points:
    if y > 2  and x < 1:
        region[0].append([x, y])
    if y > 0 and x > 1:
        region[1].append([x, y])
    if y < 0 and x > 1:
        region[2].append([x, y])
#Разбили аптеки на районы(region)
best_medicin = [[] for _ in range(len(region))]# Безопасные аптеки
for i in range(len(region)):
    max_sum_dist = 1
    for p2 in region[i]:
        sum_dist = 0
        for p3 in region[i]:
            sum_dist += dist(p2, p3)
        if sum_dist > max_sum_dist:
            max_sum_dist = sum_dist
            best_medicin[i] = p2
#Обнаружили все безопасные аптеки(best_medicin)
P_min = int(min([dist(my_coord, m) for m in best_medicin]) * 10000)#Минимальное расстояние до безопасной аптеки 
P_max = int(max([dist(my_coord, m1) for m1 in best_medicin]) * 10000)#Максимальное расстояние до безопасной аптеки
print(P_min, P_max)