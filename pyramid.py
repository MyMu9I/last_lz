def pyramid(S1,S2,H):
    x=lambda S1,S2:(S1*S2)**0.5
    return (H*(S1+S2+x(S1,S2)))/3

def run():
    S1=float(input("Введите площадь верхнего основания:"))
    S2=float(input("Введите площадь нижнего основания:"))
    H=float(input("Введите высоту:"))
    result=pyramid(S1,S2,H)
    print("Обьем усеченной пирамиды:",result)

if __name__ == "__main__":
    run()
