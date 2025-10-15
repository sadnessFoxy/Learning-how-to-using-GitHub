# hàm lamda 
my_func = lambda i:i*2
print(my_func(2))

my_func2 = lambda x,y : x*y
print(my_func2(2,3))

list_goc = [10, 9, 8, 7, 6, 1, 2, 3, 4, 5]
list_moi = list(filter(lambda a: (a%2 == 0) , list_goc))
print(list_moi)
list_moi = list(map(lambda a: a*2,list_goc))
print(list_moi)
# module
import myFunctions
x = myFunctions.cong_hai_so(2,3)
print(x)
# thư viện math trong python:
import math
x = 9.2
print(math.ceil(x))
print(math.floor(x))
# hoặc nếu muốn thành phần cụ thể thì có thể viết như sau
from math import pi,e
print(pi)
print(e)
#sử dụng hàm dir để liệt kê tất cả các tên hàm hoặc biến có trong một module:
x = dir(math)
print(x)