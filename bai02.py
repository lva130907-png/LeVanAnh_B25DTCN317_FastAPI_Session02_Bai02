""" 
1. Endpoint hiện tại trong source code là: GET /student

2. Khi gọi GET /students lại bị lỗi 404 Not Found vì source code chỉ khai báo endpoint /student, không có /students

3. Tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên
     -> Vì /student là danh từ số ít, trong khi yêu cầu là lấy danh sách nên nên dùng /students

4. dòng return students[0] chưa đúng với yêu cầu nghiệp vụ vì chỉ trả về 1 sinh viên đầu tiên, 
    không trả về toàn bộ danh sách

5. API đúng theo yêu cầu khách hàng nên có đường dẫn là : GET /students
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"}
]


@app.get("/students")
def get_students():
    return students
