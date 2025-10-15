
# câu điều kiện:
num1 = 53
if num1 == 53: 
    print("It's a little bit hard to forget you!")
else : 
    print("I'm fine now, keep move on!")
# vòng while:
while(True):
    chon=""
    try: 
        chon=int(input("Hãy nhập một số bất kì từ 1-5, Lưu ý: nếu muốn thoát thì nhấn số 0 nha \n"))
    except:
        print("Nhập số cơ mà ???")
        continue
    if chon == 1:
        print("Nice choice, nhưng không có quà cho bạn đâu! Bù lại tui sẽ cho bạn biết biệt danh của tui là SadnessFoxy")
    elif chon == 2:
        print("Hmmm đáng để cân nhắc, nhma đây là lựa chọn không có gì nên tui không tiết lộ gì hết")
    elif chon == 3:
        print("Thú vị nha, spoil nè tui yêu hai người lận")
    elif chon == 4:
        print("Số vừa đẹp lại vừa chẳng đẹp v thì tui sẽ tiết lộ cho bạn một bài hát tui vừa thích lại vừa ghét: Intension(Acountis ver của JB)")
    elif chon == 5:
        print("Số này có quan hệ mật thiết với cuộc đời của tui ")
    elif chon == 0:
        break
    else :
        print("Đã bảo nhập số từ 1-5 CƠ MÀ? Nhập lại ik")
        continue
# vòng for nè let's go:
num2 = int(input("Nhập tiếp một số bất kì nho, từ 1-10 thôi!"))

if num2 == 5:
    for i in range(1,11):
     print(i,"\n")
elif num2 == 3:
    feelings = ["hate","love","like","happy","upset","deepressed"]
    for f in range(feelings):
     print(f,"\n")
else : 
    for i in range(10,0,-1):
     print(i,"\n")

