import copy
list = [1,2,3,4,5,6,7,8,9]
# Một số hàm thông dụng đối với list:
print("Length of the list is: ",len(list))
print("Min of the list is: ",min(list))
print("Max of the list is: ",max(list))
print("Sum of the list is: ",sum(list))
# Chỉ số trong list: 
print("The first element in the list is: ",list[0])
print("The last element in the list is: ",list[-1])
print("The elements in the index from 1 to 7 ===>",list[0:7])
# in và not in:
print("9 is in the list:",(9 in list))
print("9 is not in the list:",(9 not in list))
# đếm số lần phần tử xuất hiện trong list: 
list2 = [1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,5,5,5,5,6,6,6,7,7,7,8,8,8,9,9,9]
list3 = [1,2,3,4,5]
list4 = [6,7,8,9,10]
print("The number \"1\" appear on the list {} times".format(list2.count(1)))
print("The index of number \"1\" is: {}".format(list2.index(1,1))) # với .index(chỉ số đầu ,chỉ số sau ) thì chỉ số sau biểu thị cho việc tìm kiếm bắt đầu từ index bao nhiêu
print("The list after append \"10\" into: ".format(list2.append(10)))
print("We could also extend the list by plus two list: {} ".format(list3+list4))
list3.extend([6,7,8,9,10])
print("Or we could extend the list by using extend(): {}".format(list3))
list4.insert(0,5)
print("We can add an element into the list by using insert(): {} ".format(list4)) # tại vị trí index = 0 thêm vào số 5
new_list3 = list3 + [11,12,13,14,15]
print("And if you like, you can also make a list by creating the new one {}".format(new_list3))
# thay thế hoặc xóa các phần tử trong mảng: 
super_car_list = ["Supra MK4","GTR R34","Miata MX5","Skyline 2000"]
changing1 = super_car_list.copy()
changing1 [2:4] = []
print("After delete 2 car, now the list is: {}".format(changing1))
changing2 = super_car_list.copy()
changing2[2:4]= ["Aventador","Mustang"]
print("After changging the 2 last car, the list now is: {}".format(changing2))
print(super_car_list)
changing3 = super_car_list.copy()
changing3[:] = []
print("Now the list is empty, if you don't believe you can check it by yourself: {}".format(changing3))
# hoặc nếu muốn xóa một phần tử trong list ta cũng có thể dùng pop():
list5 = super_car_list.copy()
my_choice = list5.pop(0)
print("I'm chosing: {}".format(my_choice))
print("My now garage having: {}".format(list5))
# và ta cũng có thể xóa bằng toán tử del 
del list5[2:3]
print("list5 after deleting: {}".format(list5))
list5.clear()
print("Or we can use clear() in short : {}".format(list5))
# khi đổi chỗ hai phần tử trong một list thì ta có thể làm như sau: 
temp = list[0]
list[0] = list[1]
list[1] = temp 
print("List after changing 1-2: ",list)
# duyệt mảng nè: 
for i in range(len(list)):
    print("list[{}] = {}".format(i,list[i]))
print("Hoặc ta cũng có thể duyệt ngược lại như thế này: ")
for i in reversed(list):
 print(i)
# so sánh hai mảng: 
list_a = [1,2,3]
list_b = [1,2,4]
print("We could compare two list like this: list_a < list_b is {}".format(list_a < list_b))
# sort list: với list.sort() thì sẽ làm thay đổi list còn với sorted() thì không thay đổi list(tạo ra list mới)
list_testing1 = [-10, 9, 0, -3, 6, 2, -8]
list.sort(reverse=True)
print("This is sorting the list with abs: ",sorted(list_testing1,key = abs))
print(list)
# một số cách copy list khác:
list_b = copy.copy(list_a)
list_c = list_a[:]
list_d = list_a + []
list_e = sorted(list_a)
list_sort = sorted(list)
print("The other ways to sort list:",list_b, list_c, list_d, list_e, list_sort)
# tạo một list theo cách ngắn gọn: 
so_le = [x for x in range(10) if x % 2 == 1]
print("Danh sách số lẻ từ 1-10",so_le)
# tạo 2D list: 
list_2D = [[1,2,3,4],[5,6,7,8]]
print("This is 2D list: {}".format(list_2D))
# cấp phát động list 2D: 
rows = 3
cols = 2
a = []
for row in range(rows):
    a += [[0]*cols]
a[0][0] =5
a[0][1] =3
a[1][0] =7
a[1][1] =2
a[2][0] =5
a[2][1] =8
print(a)
# cấp phát động list 2D bằng phương pháp list comprehension:
b = [([0]*cols) for row in range(rows)] 
print(b)
