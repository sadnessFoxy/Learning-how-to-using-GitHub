# set không có thứ tự có thể khai báo bằng {} hoặc bằng set():
s = set([2,3,5])
#s = {2,3,5} đây cũng là một cách khác để khai báo set
for i in range(10):
    if (i not in s): 
     print(i)
s =set()     # tạo một set rỗng
s = {"cat","cow","dog"}
s = set(["cat","cow","dog"]) # set với mỗi lần chạy kết quả sẽ cho ra một kết quả khác với kq ban đầu cụ thể là ở vị trí các phần tử không cố định vì set không có thứ tự khi khai báo
print(s)
s = set("wahoo") # và set cũng không lặp lại các phần tử đã có vd như khi chạy dòng này thì set bỏ qua một chữ o trong chữ "wahoo"
print(s)
s = set([1,2,3,4,5,1,2,3,4,5,1,2,3,4,5])
s = set(["có","hay","không"]) # nếu tạo set list thì các phần tử được in ra theo thứ tự cố định
print(s)
# Các phần tử trong set không thể bị thay thế nhưng khi ta dùng add thì vẫn có thể chèn phần tử vào 
# Lưu ý {} không là một empty set():
s_1 = {}
print(type(s)) # nếu set có dữ liệu thì kiểu của nó là set
print(type(s_1)) # còn nếu set không có dữ liệu bên trong thì gọi là dictionary hay còn gọi tắt là dict
# Một số tính chất cần lưu ý của set: 
# a) là tập hợp các phần tử không có thứ tự, chỉ mục không có ý nghĩa với set
# b) Các phần tử là duy nhất( không trùng nhau )
# c) Set không thể chứa các phần tử có thể thay đổi được như một list hoặc một tupple 

s1 = set(["sets", "are", "mutable", "too"])
print("s1:",s1)
s2 = [s1]
print("s2:",s2)
s3 = set(s1)

s1 = {2,3,2,4,5}
print(len(s1))
# copy thử rồi add vào và clear(): 
s_copy = s1.copy()
s_copy.add(6)
print( "sau khi add: " ,s_copy)
s_copy.clear()
print( "sau khi clear: ",s_copy)

