from math import *
f = open("/home/nikitakarsuncev/Documents/python_project/Во_Все_Тяжкие_27_Б.txt")
f.readline()
my_coord = list(map(float, f.readline().replace(",", ".").split()))
points = [list(map(float, z.replace(",", ".").split())) for z in f]
region = []
epsilon = 0.65 # Минимальное расстояние между 2 аптеками чтобы они были в 1 районе
# Считали данные и создали переменные, необходимые для работы
while len(points) > 0:
    region.append([points[0]])
    del points[0]
    for p in region[-1]:
        for p1 in points[:]:
            if dist(p, p1) <= epsilon:
                region[-1].append(p1)
                points.remove(p1)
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