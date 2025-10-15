# tuple bản chất là một list nhưng lại là một list bất biến(có nghĩa là giá trị trong tuple không thể bị thay đổi)
a = [1,2,3,4]
t = tuple(a)
print(t)
list_dan_xen = ["Hello the world",55,"this is Foxy"]
print(list_dan_xen)
print(list_dan_xen[0:2])
t_1 = tuple(list_dan_xen[0:2])
print(t_1)
# tuple có thể unpack
my_tuple = (1,2,3,4)
a,b,c,d = my_tuple
print(a)
print(b)
print(c)
print(d)
# tạo một tuple:
t = (42)
print(type(t), t*5)
t = (42,)
print(type(t), t*5)
t = (42,2) 
print(type(t),t*5)
# các hàm và toán tử trên tuple:
list_dan_xen_1 = ["Quantrimang.com",[2,4,6],(1,2,3)]
t_2 = tuple(list_dan_xen_1)
print("========")
print(t_2[0][5])
print(t_2[1][2])
# không thể xóa phần tử trong tuple nhưng có thể xóa toàn bộ tuple: 
del t_2
#print(t_2) # lệnh chạy ra sẽ bảo không có t_2 vì t_2 đã bị xóa
print(t_1)
print("numbers of \"l\" is: ",t_1[0].count("l")) # Nếu một phần tử mà ta gọi đến là một mảng thì cần trỏ index vào như ở t_1
#thì nếu ta chỉ để t_1.count('l') nó sẽ ra 0 vì trong t_1 lần lượt là một chuỗi và số nên để chính xác phải trỏ vào vị trí cụ thể như t_1[0]

