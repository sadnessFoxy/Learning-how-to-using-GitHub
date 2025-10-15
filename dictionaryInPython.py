# để tạo một từ điển rỗng thì dùng dict() hoặc {}
empty_dict = dict()
empty_dict1 = {}
print(empty_dict)
print(empty_dict1)

pairs = [("cow",5),("dog",9),("cat",8)]
dict1 = dict(pairs)
dict2 = {"cow":5,"dog":9,"cat":8}
print(dict1)
print(dict2)

age= dict()
key  = "Tom"
value = 38
age[key]=value
print(age)
print(age[key])

#dict() không có thứ tự biểu diễn:
numbers = {2:100,4:200,8:300}
print(numbers)
#mỗi cặp key : value của dict là duy nhất
d = dict()
d[2] = 400
d[2] = 100
d[2] = 200
print(d[2])
#giá trị ở key là giá trị không thể thay đổi(cố định,không thể thêm hoặc bớt)
#vd như nếu chạy dòng sau
# d = dict()
# a = [1]
# d[a] = 42  ở đây sẽ báo lỗi vì list là một biến có thể thay đổi nên hệ thống không cho phép nó làm key 

d = dict()
a = [1,2]
d["Khoa"] = a
print(d)
print(d["Khoa"]) 
a += [3]
print(d["Khoa"])

d = {1:'a',2:'b',3:'c'}
for key in d:
    print(d[key])

#hàm get(): nhập một cặp key:default vào nếu có gt tương ứng với key thì nó sẽ trả về, nếu không sẽ trả về default
print(d.get(1))
print(d.get(1,42))
print(d.get(0))
print(d.get(0,42))
#dùng toán tử del để xóa một phần tử khỏi dict:
print(d)
del d[1]
print(d)
# ta có thể trả về một danh sách đối tượng dùng items hoặc keys:
print(list(d.items()))
print(list(d.keys()))

Dict = {"Khoa":58,"Thư":72,"Hòa":21,"Phát":134,"Nguyệt":53}
Students = list(Dict.keys())
Students.sort()
print(Students)
for S in Students:
    print(":".join((S,str(Dict[S]))))

# ta có thể cập nhật một dict  bằng lệnh update():
Dict1 = {"Khoa":58,"Thư":72,"Hòa":21,"Phát":134,"Nguyệt Linh":53}
Dict.update(Dict1)
print(Dict)