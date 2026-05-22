input_string = input("Nhập một số thập phân: ")
float_number = float(input_string)
rounded_number = round(float_number)
integer_result = int(rounded_number)

print(f"Số sau khi làm tròn và chuyển thành số nguyên: {integer_result}")