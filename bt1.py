# Phần 1: Chỉ ra lỗi bằng test case cụ thểDưới đây là bảng 2 test 
# case chi tiết để chứng minh API đang bị sai logic nghiệp vụ:STTDữ 
# liệu gửi lên (Request Body)Kết quả hiện tại (Actual Result)Kết quả 
# đúng mong muốn (Expected Result)Lỗi phát hiện (Bug Description)
# 1{"code": "SP001", "name": "Laptop ASUS", "price": 18000000, "stock": 5}
# Hệ thống vẫn tạo thành công sản phẩm mới với mã SP001 và trả về 200 OK
# .Hệ thống phải báo lỗi (ví dụ: 400 Bad Request), không cho phép tạo vì
# mã SP001 đã tồn tại.API không kiểm tra trùng mã sản phẩm (code) trước khi
# thêm vào danh sách.2{"code": "SP002", "name": "Chuột Gaming", "price": 500000, "stock": 20}
# Hệ thống vẫn tạo thành công sản phẩm mới với mã SP002 và trả về 200 OK.Hệ thống phải báo lỗi,
# không cho phép tạo vì mã SP002 đã tồn
# tại.API hoàn toàn bỏ qua việc quét tính duy nhất của trường code trong mảng dữ liệu.



from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel

app = FastAPI()

products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]

class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

@app.post("/products")
def create_product(product: ProductCreate):
    for p in products:
        if p['code'] == product.code:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail='Mã sản phẩm đã tồn tại trong danh sách')
    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    products.append(new_product)
    return {
        "message": "Create product successfully",
        "data": new_product
    }