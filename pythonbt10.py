def tong_chuoi(chuoi):
    tong=0
    for ki_tu in chuoi:
        if ki_tu.isalpha():
            tong+=ord(ki_tu.lower())-ord('a')+1
    return tong
chuoi1=input("Nhap chuoi thu nhat: ")
chuoi2=input("Nhap chuoi thu hai: ")
tong1=tong_chuoi(chuoi1)
tong2=tong_chuoi(chuoi2)
print(f"Tong chuoi 1: {tong1}")
print(f"Tong chuoi 2: {tong2}")
if tong1==tong2:
    print(f"{chuoi1} bang {chuoi2}")
else:
    print("Hai chuoi khong bang nhau theo tong gia tri ki tu")