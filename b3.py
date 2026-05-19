# input: tên , tuổi bệnh nhân
# sử dụng if else để xữ lý logic bài

patient_name = input("nhập tên bệnh nhân: ")
if(patient_name == ""):
    print("tên không được để trống")
    exit()

patient_age = int(input("nhập tuổi bệnh nhân: "))
if(patient_age < 0 or patient_age > 150):
    print(" Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit()

if(patient_age > 80):
    Rating = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
elif(patient_age >= 6 and patient_age <= 79):
    Rating = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
else:
    Rating = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."


# in ra
print("--- KẾT QUẢ ---")
print(f"tên: {patient_name}")
print(f"tuổi: {patient_age}")
print(f"kết quả phân luồng: {Rating}")