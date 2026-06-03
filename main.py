employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}
employee["base_salary"] = 15000000
employee["status"] = "official"
employee.pop("department")

print (f"Mã nhân viên: {employee.get('employee_id')}")
print (f"Họ tên nhân viên: {employee.get('full_name')}")
print (f"Thông tin nhân viên sau xử lý: {employee}")

# Dictionary employee gồm những key: employee_id, full_name, department, status
# employee_id = employee[0] gây lỗi vì để truy xuất dữ liệu trong dict phải truy xuất vằng key chứ 
# không phải lấy chỉ số index. Dictionary không truy cập phần tử bằng index giống list
# full_name = employee["name"] lỗi vì lấy sai key (key đúng là full_name) 
# và khi lấy như vậy sẽ trả về lỗi nếu không có key
# vậy nên phải dùng bằng cách trên code của tôi. employee["employee_status"] = "official" chưa đúng
# vì sai key. Muốn cập nhật trạng thái nhân viên, cần dùng key status
# employee.append("base_salary", 15000000) sai vì không thể xài append cho dict
# thay vào đó dùng cách của tôi sẽ hợp lý hơn, nêu như có key tồn tại thì là update, 
# không thì là thêm mới key vào dict
# del employee["team"] sai vì không có key nào tên team
# Muốn xóa thông tin phòng ban, cần dùng key "department"