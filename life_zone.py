# константы
L_SUN = 3.86 * (10**33)  # светимость Солнца
D_AU = 149597870700      # 1 астрономическая единица в метрах

def radius_zone(svetimost_star):
    x = lambda a, b: (a / b) ** 0.5  # формула расчёта
    distance_au = x(svetimost_star, L_SUN)
    return distance_au

def run():
    L_star = float(input("Введите светимость звезды: "))
    au = radius_zone(L_star)
    print("Средний радиус обитаемой зоны:", round(au, 8), "а.е.")  # вычисляем радиус

if __name__ == "__main__":
    run()
