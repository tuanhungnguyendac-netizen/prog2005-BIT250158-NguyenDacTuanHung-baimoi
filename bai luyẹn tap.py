#bài 6
string = "5; 7; 8; -2; 8; 11; 13; 9; 10"
#in dòng riêng
arr = string.split(';')
for i in arr:
    print(i)

#in có bnhieu số chẵn:
dem_chan = 0
for x in arr:
    num = int(x)
    if num % 2 == 0:
        dem_chan = dem_chan + 1
print('có',dem_chan,'số chẵn')

#in có bnhieu số am:
dem_am = 0
for j in arr:
    num = int(j)
    if num < 0:
        dem_am = dem_am + 1
print('có',dem_am,'số âm')

# tính số trung bình
tong = 0
for k in arr:
    num = int(k)
    tong = tong + num
trung_binh = tong / len(arr)
print('trung bình cộng', trung_binh)


# bài 1
a = 10
b = 4
c = (a**2 + b**2) / (a-b)
print(c)

# bài 2
a1 = int(input('Nhập số 1: '))
a2 = int(input('Nhập số 2: '))
a3 = a1 // a2
print('chia lấy nguyên:', a3)
a4 = a1 % a2
print('chia lấy dư:',a4)
a5 = a1**a2
print( 'mũ:',a5)
a6 = (a1*a2)**0.5
print('căn bậc 2:',a6)
a7 = a1 / a2
print('làm tròn:',round(a7))

# bài 3
n = int(input('Nhập vào: '))
dem = 0
for i in range(1, 11):
    result = n * i
    dem = dem + 1
    print(f'{n} * {i} = {result}')

# bài 4
dem1 = 0
for i in range(1, 101):
    if i % 3 !=0:
        print('ta có các số: ',i)
        dem = dem + 1

# bài 5
matrix = [
    [1, 12, 4, 5],
    [2, 5, 1, 16],
    [4, 18, 9, 0],
    [12, 8, 9, 3],
]
for i in matrix:
    print(i)
hang = int(input('Nhập số hàng:'))
print('Hang', hang, 'là:', matrix [hang-1])
cot = int(input('Nhập vào số cột: '))
for i in range(len(matrix)):
    print(matrix[i][cot-1])
max_value = matrix[0][0]
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if matrix [i][j] > max_value:
            max_value = matrix[i][j]
print('Giá trị lớn nhất là: ', max_value)

# bài 7
class Student:
    def __init__(self, name, diem):
        self.name = name
        self.diem = diem
sinh_vien_1 = Student('Hưng', 9)
sinh_vien_2 = Student('Huy', 6)
print('sinh vien 1', sinh_vien_1.name, 'điểm', sinh_vien_1.diem)
print('sinh viên 2', sinh_vien_2.name, 'điểm', sinh_vien_2.diem)

#bài 8
diem = int(input('Nhập vào số điểm sinh viên: '))
if 0 <= diem <=10:
    print('Giá trị hợp lệ')
else:
    print('Không tồn tại')



