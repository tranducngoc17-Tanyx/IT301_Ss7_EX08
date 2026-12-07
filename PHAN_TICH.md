# PHÂN TÍCH LỖI

## 1. Lỗi ở thao tác Bài trước

Sau khi gọi `play_first()`, con trỏ `current` trỏ tới node `ZM001`. Gọi tiếp `next_song()` thì `current` đi theo liên kết `next` và chuyển tới node `ZM002`.

Trong code cũ, `prev_song()` cũng dùng `self.current = self.current.next`. Vì vậy, dù bấm Bài trước, chương trình vẫn đi theo chiều `next`, từ `ZM002` sang `ZM003`.

Muốn lùi đúng thì phải đổi dòng gán thành `self.current = self.current.prev`.

## 2. Nguyên nhân của AttributeError

Ở lần bấm Bài trước thứ hai của code cũ, `current` đang trỏ tới `ZM003`. Node này là node cuối nên `current.next` có giá trị `None`.

Lệnh `self.current = self.current.next` làm cho `current` trở thành `None`. Ngay sau đó, câu lệnh return truy cập `self.current.value`, tức là đang lấy thuộc tính `value` của `None`, nên Python báo:

`AttributeError: 'NoneType' object has no attribute 'value'`.

Sau phép gán này, thông qua `current`, trình phát không còn biết node bài hát nào đang được chọn nữa.

## 3. Vì sao cần kiểm tra biên trước khi di chuyển?

Nếu đang ở bài cuối thì không có node tiếp theo. Nếu vẫn di chuyển bằng `next`, `current` sẽ thành `None`. Tương tự, ở bài đầu mà vẫn đi theo `prev` thì cũng làm mất con trỏ hiện tại.

Vì vậy cần kiểm tra trước. Nếu đã ở biên thì chỉ trả về thông báo và giữ nguyên `current`, không thực hiện phép gán di chuyển.

- Đang ở bài cuối: `self.current is not None and self.current.next is None`.
- Đang ở bài đầu: `self.current is not None and self.current.prev is None`.

Cần kiểm tra `current is not None` trước để tránh truy cập `next` hoặc `prev` khi chưa có bài nào được chọn.

## 4. Trường hợp chưa phát bài nào

Với một đối tượng `Player` mới, `current` được khởi tạo là `None`.

Trong code cũ, `next_song()` chạy lệnh `self.current = self.current.next`. Vì `current` là `None`, lỗi xảy ra ngay tại dòng này do không thể đọc thuộc tính `next` của `None`. Thông báo lỗi là:

`AttributeError: 'NoneType' object has no attribute 'next'`.

Trong code đã sửa, cả `next_song()` và `prev_song()` đều kiểm tra `current` trước. Nếu chưa có bài đang phát thì trả về `Chưa phát bài nào.`.

## 5. Trường hợp danh sách rỗng trong play_first()

Trong code cũ, `play_first()` gán `current = head`. Khi danh sách rỗng thì `head` là `None`, nên `current` cũng là `None`. Dòng return tiếp theo truy cập `current.value` và gây lỗi `AttributeError: 'NoneType' object has no attribute 'value'`.

Code đã sửa kiểm tra `head` trước. Nếu danh sách rỗng thì trả về `Danh sách phát đang trống.`. Nếu có bài thì mới gán `current = head` và trả về tên bài đang phát.

## 6. Kết quả sau khi sửa

Các phương thức xử lý đúng những trường hợp: phát bài đầu, chuyển tiếp, lùi lại, đang ở bài đầu, đang ở bài cuối, chưa phát bài nào và danh sách rỗng. Khi không thể di chuyển, `current` được giữ nguyên.

Mỗi thao tác phát, chuyển tiếp hoặc lùi lại chỉ cần kiểm tra và cập nhật một vài con trỏ nên có độ phức tạp thời gian O(1) và bộ nhớ phụ O(1).
