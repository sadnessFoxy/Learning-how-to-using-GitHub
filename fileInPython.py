# hàm open trong file:
# file_open = open(file_name,[access_model],[buffering])
#  với file_name là tên file
#     access_model là các chế độ của file được mở ra như read, write, append,..
#     buffering là thông số đệm cho file( mặc định bằng 0 )
file = open("filene.txt","w+")
print("tên của file là: ",file.name)
print("file đang đóng hay mở: ",file.closed)
print("file đang được mở trong chế độ: ",file.mode)
# sử dụng phương thức close() để đóng file 
file.close()
f = open("C:\Learning Documents\Python\TestingPython\myfile.txt","r",encoding="utf-8")
line1=f.readline()
line2=f.readline()
print("Dòng 1:",line1)
print("Dòng 2:",line2)
f.close()
f = open("C:\Learning Documents\Python\TestingPython\myfile.txt","w+",encoding="utf-8")
f.write("anh là con giời")
f.write("cả đời bên em")