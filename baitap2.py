# Phần 1: Phân tích lỗi
# Câu 1: Endpoint hiện tại có Path Parameter không?
# Có.
# Endpoint được khai báo là:
# @app.get("/orders/status/{status}")
# Trong đó:
# {status}
# là Path Parameter, giúp FastAPI nhận giá trị trực tiếp từ URL.
# Câu 2: Path Parameter trong bài này là gì?
# Path Parameter là:
# status
# Khi người dùng gọi API:
# GET /orders/status/pending
# thì:
# status = "pending"
# Câu 3: Khi gọi /orders/status/pending, biến status nhận giá trị gì?
# Khi gọi:
# GET /orders/status/pending
# tham số trong hàm sẽ nhận:
# status = "pending"
# Tương tự:
# URL	Giá trị của status
# /orders/status/pending	"pending"
# /orders/status/paid	"paid"
# /orders/status/cancelled	"cancelled"
# Câu 4: Vì sao API hiện tại trả về sai dữ liệu?
# Mặc dù API đã nhận được giá trị của status, nhưng chương trình không sử dụng giá trị này để lọc dữ liệu.
# Thay vào đó, hàm trả về toàn bộ danh sách orders, nên kết quả luôn chứa tất cả đơn hàng bất kể trạng thái là gì.
# Câu 5: Dòng code nào đang khiến API bỏ qua giá trị status?
# Dòng gây lỗi là:
# return orders
# Dòng này trả về toàn bộ danh sách đơn hàng mà không kiểm tra:
# order["status"] == status
# Do đó, Path Parameter có tồn tại nhưng không được sử dụng trong logic xử lý.

from fastapi import FastAPI

app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

VALID_STATUS = ["pending", "paid", "cancelled"]


@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    if status not in VALID_STATUS:
        return {
            "message": "Trạng thái đơn hàng không hợp lệ"
        }

    result = []

    for order in orders:
        if order["status"] == status:
            result.append(order)

    return result