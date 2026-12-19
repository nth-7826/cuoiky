# name=input('nhap ten:')
# mssv= input('nhap mssv:')
# lop= input('nhap lop:')
# year=int(input('nhap nam sinh:'))
# number= 2026-year
# print(f' Chao {name}, nam 2026 ban {number}')
# print(f'ho va ten:{name}')
# print(f'mssv:{mssv}')
# print(f'lop:{lop}')

# in_put=int(input('nhap so giay:'))
# gio= in_put//3600
# phut= (in_put%3600)//60
# giay= in_put%60
# print(f'{gio}:{phut}:{giay}')
# diem= float(input('nhap diem:'))

# if diem>=9.0:
#     xep_loai="Xuất sắc"
# elif diem >= 8.0:
#     xep_loai = "Giỏi"
# elif diem>= 6.5:
#     xep_loai="Khá"
# else:
#     ep_loai="Cần cố gắng"
# print(xep_loai)


a=float(input('nhap a:'))
b=float(input('nhap b:'))
c=float(input('nhap c:'))
if a==0:
    if b==0:
        if c==0:
            print('vo so nghiem')
        else:
            print('vo nghiem')
    else:
        print(f'x= {-c/b}')
else:
    delta= b*b-4*a*c
    if delta<0:
        print('vo nghiem')
    elif delta==0:
        print('nghiem kep')
    else:
        print(f'x1={(-b + sqrt(delta))/(2*a)}')
        print(f'x1={(-b -  sqrt(delta))/(2*a)}')
    

