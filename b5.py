"""
Họ và tên bệnh nhân
Mã bệnh nhân
Tuổi
Nhiệt độ cơ thể
Nhịp tim
Cân nặng
Khoa/phòng khám cần chuyển tới"""



print("==============================================")
print("     KIOSK TIẾP NHẬN & KHAI BÁO Y TẾ")
print("        BỆNH VIỆN ĐA KHOA SỨC KHỎE VÀNG")
print("==============================================")

patient_name = input(
    "\n[Vui lòng nhập] HỌ VÀ TÊN bệnh nhân: "
)

patient_id = input(
    "[Vui lòng nhập] MÃ BỆNH NHÂN "
)

patient_age = input(
    "[Vui lòng nhập] TUỔI bệnh nhân bằng số nguyên "
)

body_temperature = input("[Vui lòng nhập] NHIỆT ĐỘ cơ thể theo độ C ")
heart_rate = input("[Vui lòng nhập] NHỊP TIM theo nhịp/phút ")
body_weight = input("[Vui lòng nhập] CÂN NẶNG theo kg ")
department_name = input("[Vui lòng nhập] KHOA / PHÒNG KHÁM ")


patient_age = int(patient_age)
body_temperature = float(body_temperature)
heart_rate = int(heart_rate)
body_weight = float(body_weight)



print("\n")
print("==============================================")
print("         PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("==============================================")

print(f"Họ tên bệnh nhân : {patient_name}")
print(f"Mã bệnh nhân     : {patient_id}")
print(f"Tuổi             : {patient_age}")
print(f"Nhiệt độ cơ thể  : {body_temperature} °C")
print(f"Nhịp tim         : {heart_rate} nhịp/phút")
print(f"Cân nặng         : {body_weight} kg")
print(f"Khoa tiếp nhận   : {department_name}")

print("==============================================")
print("THÔNG BÁO: TIẾP NHẬN BỆNH NHÂN THÀNH CÔNG")
print("==============================================")


print("\n")


print("patient_name      =", type(patient_name))
print("patient_id        =", type(patient_id))
print("patient_age       =", type(patient_age))
print("body_temperature  =", type(body_temperature))
print("heart_rate        =", type(heart_rate))
print("body_weight       =", type(body_weight))
print("department_name   =", type(department_name))
