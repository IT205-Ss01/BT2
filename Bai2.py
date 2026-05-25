# trong Python, khi ta input dữ liệu vào thì mặc định dữ liệu sẽ được lưu trữ dưới dạng String
# vì vậy phải ép kiểu dữ liệu để tính toán

print("-- Hệ Thống Nhập chỉ số sinh tồn---")
name_patient = input("nhập tên bệnh nhân :")
weight = float(input("Nhập cân nặng :"))

print("-- kiểm tra dữ liệu --")
print("Bệnh nhân :",name_patient)
print("cân nặng :",weight)

print("kieu du liệu của weight là :",type(weight))