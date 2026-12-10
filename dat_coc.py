"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối). Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0. Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        new_node = Node(value)
        if self.tail is None:
            # danh sách rỗng: node mới vừa là head vừa là tail
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Giá trị của node thứ index (đếm từ 0); ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or index >= self.count():
            raise IndexError("Chỉ số ngoài phạm vi")
        current = self.head
        for _ in range(index):
            current = current.next
        return current.value

    def insert_at(self, index, value):
        """Chèn value để nó đứng ở chỉ số index (0 là trước head, count() là sau tail); ngoài 0..count() báo IndexError("Chỉ số ngoài phạm vi")."""
        size = self.count()
        if index < 0 or index > size:
            raise IndexError("Chỉ số ngoài phạm vi")

        if index == size:
            # chèn cuối (cũng đúng khi danh sách rỗng, size = 0)
            self.add_last(value)
        elif index == 0:
            # chèn đầu: node mới trỏ vào head cũ, rồi thành head mới
            self.head = Node(value, self.head)
        else:
            # chèn giữa: đi tới node đứng trước vị trí cần chèn
            before = self.head
            for _ in range(index - 1):
                before = before.next
            before.next = Node(value, before.next)

    def remove_at(self, index):
        """Xóa node ở chỉ số index, trả về giá trị; ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or index >= self.count():
            raise IndexError("Chỉ số ngoài phạm vi")

        if index == 0:
            removed = self.head
            self.head = removed.next
            if self.head is None:
                # xóa node duy nhất: danh sách rỗng, tail cũng phải về None
                self.tail = None
        else:
            before = self.head
            for _ in range(index - 1):
                before = before.next
            removed = before.next
            before.next = removed.next
            if removed is self.tail:
                # xóa node cuối: tail lùi về node đứng trước
                self.tail = before
        return removed.value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Mã khách viết hoa, bỏ khoảng trắng; sai dạng báo ValueError("Mã khách phải có dạng KH và 3 chữ số"),
    đã có báo ValueError("Khách <mã> đã có trong danh sách")."""
    code = "".join(text.split()).upper()  # bỏ mọi khoảng trắng rồi viết hoa

    if len(code) != 5 or not code.startswith("KH"):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    for ch in code[2:]:
        if ch not in "0123456789":
            raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError("Khách %s đã có trong danh sách" % code)
        current = current.next
    return code


def parse_position(text, largest):
    """Vị trí (số nguyên 1..largest). Không phải số nguyên: ValueError("Vị trí phải là số nguyên");
    ngoài khoảng: ValueError("Vị trí phải từ 1 đến <largest>")."""
    try:
        position = int(text.strip())
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")
    if position < 1 or position > largest:
        raise ValueError("Vị trí phải từ 1 đến %d" % largest)
    return position


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    code = check_code(customers, text)
    customers.add_last(code)
    return code, customers.count()


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí 1..count()+1; trả về (mã, vị trí). Kiểm tra mã trước, vị trí sau."""
    code = check_code(customers, text)
    position = parse_position(position_text, customers.count() + 1)
    customers.insert_at(position - 1, code)  # vị trí đếm từ 1, chỉ số đếm từ 0
    return code, position


def cancel_at(customers, position_text):
    """Hủy suất ở vị trí 1..count(); trả về (mã, vị trí). Danh sách rỗng báo ValueError("Danh sách đặt cọc đang trống")."""
    size = customers.count()
    if size == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    position = parse_position(position_text, size)
    code = customers.remove_at(position - 1)
    return code, position


def page(customers, start_text):
    """Tối đa PAGE_SIZE khách từ vị trí start (1..count()): list các cặp (vị trí, mã)."""
    start = parse_position(start_text, customers.count())

    # đi tới node ở vị trí start
    current = customers.head
    for _ in range(start - 1):
        current = current.next

    result = []
    position = start
    while current is not None and len(result) < PAGE_SIZE:
        result.append((position, current.value))
        current = current.next
        position += 1
    return result