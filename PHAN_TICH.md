# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem toàn bộ | lựa chọn "1" (chuỗi) | `to_text()` và `Tổng: <n> khách` | Chọn cách xem sai: `Lựa chọn không hợp lệ.` |
| 1. Xem một trang | lựa chọn "2", vị trí bắt đầu (chuỗi) | các dòng `<vị trí>. <mã>`, tối đa 3 dòng | Trang cuối chỉ in 2 hoặc 1 khách (bẫy 3). Vị trí sai: `Lỗi: Vị trí phải là số nguyên` hoặc `Lỗi: Vị trí phải từ 1 đến <n>` |
| 2. Khách đặt cọc | mã khách (chuỗi) | `Đã nhận cọc của <mã>, vị trí <n>.` | `Lỗi: Mã khách phải có dạng KH và 3 chữ số`, `Lỗi: Khách <mã> đã có trong danh sách` |
| 3. Chèn khách ưu tiên | mã khách (chuỗi), vị trí (chuỗi) | `Đã chèn khách ưu tiên <mã> vào vị trí <k>.` | Kiểm tra mã trước (sai dạng, trùng), rồi mới kiểm tra vị trí: `Lỗi: Vị trí phải từ 1 đến <n + 1>` |
| 4. Hủy suất | vị trí (chuỗi) | `Đã hủy suất của <mã> ở vị trí <k>.` | Danh sách rỗng: `Lỗi: Danh sách đặt cọc đang trống`; vị trí sai: `Lỗi: Vị trí phải từ 1 đến <n>` |
| 5. Thoát | không | `Tạm biệt!` | Menu chính nhập sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

```
tạo danh sách mẫu bằng make_list()
lặp mãi:
    in menu chính, đọc lựa chọn
    thử (try):
        nếu 1: hỏi cách xem
                  "1" -> in to_text và tổng
                  "2" -> hỏi vị trí bắt đầu, gọi page(), in từng dòng
                  khác -> in "Lựa chọn không hợp lệ."
        nếu 2: hỏi mã, gọi deposit(), in kết quả
        nếu 3: hỏi mã, hỏi vị trí, gọi prioritize(), in kết quả
        nếu 4: hỏi vị trí, gọi cancel_at(), in kết quả
        nếu 5: thoát vòng lặp
        khác : in "Lựa chọn không hợp lệ."
    bắt ValueError: in "Lỗi: <thông báo>" rồi quay lại menu
```

Các hàm nghiệp vụ không dùng `input()`, `print()`; chỉ `main.py` mới nhập, xuất và bắt lỗi nên chương trình không bị dừng khi nhập sai.

## 3. Sơ đồ con trỏ khi chèn, hủy

Ví dụ danh sách: `A -> B -> C`, head = A, tail = C.

**Chèn vào vị trí 1 (chỉ số 0)** chèn X:
```
trước:  head -> A -> B -> C <- tail
bước 1: X.next = A            (X -> A)
bước 2: head = X
sau:    head -> X -> A -> B -> C <- tail
```
Chỉ đổi `head`; `tail` giữ nguyên. Nếu danh sách rỗng thì X vừa là `head` vừa là `tail`.

**Chèn vào giữa (vị trí 3, chỉ số 2)** chèn X giữa B và C:
```
trước:  A -> B -> C
bước 1: X.next = C            (before = B, X.next = before.next)
bước 2: B.next = X
sau:    A -> B -> X -> C
```
Chỉ node B đổi `next`; `head`, `tail` giữ nguyên.

**Chèn vào vị trí n + 1 (cuối)** chèn X:
```
trước:  A -> B -> C <- tail
bước 1: C.next = X            (tail.next = X)
bước 2: tail = X
sau:    A -> B -> C -> X <- tail
```
Node C đổi `next` và `tail` chuyển sang X.

**Hủy vị trí n (cuối)** xóa C:
```
trước:  A -> B -> C <- tail
bước 1: B.next = None         (before.next = removed.next)
bước 2: tail = B
sau:    A -> B <- tail
```
Node B đổi `next` và `tail` lùi về B. Nếu hủy vị trí 1 thì `head = head.next`; nếu danh sách còn 1 node thì `head` và `tail` cùng về `None`.

## 4. Số node đi qua và Big-O

Gọi n là số khách, k là vị trí người dùng nhập (đếm từ 1).

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| `get` | n node để đếm kiểm tra phạm vi, thêm k - 1 bước để tới node | O(n) |
| `insert_at` | n node để đếm, thêm k - 1 bước để tới node đứng trước | O(n) |
| `remove_at` | n node để đếm, thêm k - 1 bước để tới node đứng trước | O(n) |
| `page` | n node để đếm, thêm k - 1 bước tới đầu trang, rồi tối đa 3 node | O(n) |

Phần thao tác thật sự (đổi con trỏ) chỉ tốn k - 1 bước. Vì các hàm gọi `count()` để kiểm tra phạm vi nên luôn phải duyệt thêm n node, do đó Big-O tổng là O(n).

## 5. So với list Python

Chèn ở vị trí 1:

- **List Python** (`insert(0, x)`): phải dời toàn bộ n phần tử sang phải một ô, tốn O(n).
- **Danh sách liên kết**: chỉ tạo node mới và đổi `head`, không phải dời ai, phần chèn thật sự là O(1). Trong bài này vì có gọi `count()` để kiểm tra nên tổng vẫn là O(n).

Ngược lại, truy cập theo vị trí (`get`, `page`) thì list Python là O(1) vì truy cập thẳng theo chỉ số, còn danh sách liên kết phải đi từng node từ `head` nên tốn O(k). Danh sách liên kết hợp với bài này vì thao tác chính là chèn và hủy, ít khi truy cập ngẫu nhiên.