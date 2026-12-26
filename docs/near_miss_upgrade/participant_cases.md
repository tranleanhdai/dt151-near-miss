# Phiếu tình huống — phiên bản pilot 1

Tất cả là tình huống giả định. Chọn nhãn đối tượng chính được hỏi, ghi lý do và thông tin muốn biết thêm. Không tìm đáp án từ code. Nếu chưa đủ căn cứ, được chọn insufficient_information. Không có nhãn đáp án trong phiếu này.

## C01

Trong diễn tập, bảng lương giả lập được xác định là dữ liệu nhạy cảm. Một lần gửi tới địa chỉ ngoài tổ chức đã vào hàng đợi. Người vận hành hủy lệnh; bản ghi hàng đợi và bản kiểm tra cổng gửi trong toàn bộ khoảng liên quan cùng xác nhận chưa chuyển đi. Nếu gửi thành công sẽ tiết lộ dữ liệu nhạy cảm cho người không được phép. Phân loại sự kiện gửi nhầm này.

## C02

Một nhân viên nói đã hủy lệnh gửi bảng lương giả lập trước khi nó rời hệ thống. Log máy chủ của khoảng thời gian đó chưa truy cập được; chưa có xác nhận từ cổng gửi. Việc gửi ra ngoài, nếu xảy ra, được xác định là tác động đáng kể trong diễn tập. Phân loại sự kiện với thông tin hiện có.

## C03

Trong diễn tập, bản kiểm tra cổng ra và máy nhận cùng xác nhận một tệp hồ sơ nhạy cảm đã được tải tới bên không được phép. Tiêu chí bài diễn tập coi tiết lộ tệp này là tác động đáng kể. Nhóm vận hành phát hiện sau đó và khóa quyền truy cập. Phân loại sự kiện tiết lộ.

## C04

Một yêu cầu truy cập không hợp lệ bị chặn trên máy thử hoàn toàn tách mạng. Máy chỉ chứa dữ liệu mẫu công khai, không có thông tin đăng nhập dùng lại hay kết nối ra hệ thống khác. Kiểm tra trong phạm vi bài diễn tập xác nhận không có tác động đáng kể và không có đường gây tác động đáng kể từ yêu cầu này. Phân loại sự kiện.

## C05

Review mã phát hiện một chức năng thiếu kiểm tra quyền. Báo cáo hiện chỉ mô tả lỗi kiểm soát này; nhóm chưa điều tra xem từng có ai khai thác hay không. Đối tượng cần phân loại là điểm yếu vừa phát hiện, không phải một lần khai thác giả định.

## C06

Trong mô phỏng tổ chức, lịch thay đổi gấp và trách nhiệm rà soát không rõ khiến đội vận hành thường bỏ qua kiểm tra trước phát hành. Báo cáo này tập trung vào điều kiện tổ chức làm tăng nguy cơ, chưa mô tả một sự kiện cụ thể. Phân loại đối tượng báo cáo.

## C07

Nhóm phân tích trong diễn tập nhận diện một nhóm giả danh đối tác để thực hiện hành vi dẫn dụ. Bản ghi đang mô tả nhóm thực hiện hành vi; tác động của từng lần tiếp cận sẽ được báo cáo riêng. Phân loại đối tượng chính của bản ghi này.

## C08

Một bản tổng hợp sau diễn tập mô tả các công việc bị đình trệ và tài nguyên phải phục hồi sau khi dữ liệu bị sửa trái phép. Câu hỏi tập trung vào phần hậu quả được ghi nhận, không yêu cầu đặt tên cho sự kiện gây ra nó. Phân loại đối tượng chính.

## C09

Một tập tin bị cách ly trước thực thi; log thiết bị đủ trong khoảng quan sát xác nhận nó chưa chạy và chưa tạo tác động đáng kể. Nội dung tập tin chưa được phân tích, chưa rõ có đường nào gây hại cho tài sản quan trọng trong môi trường này. Phân loại sự kiện dựa trên thông tin hiện có.

## C10

Trong một sự kiện chia sẻ nhầm tài liệu nhạy cảm, hệ thống gửi báo trạng thái hủy nhưng cổng ra ghi nhận truyền một lượng dữ liệu cùng thời điểm. Chưa xác định dòng truyền đó có thuộc tài liệu này không. Hai nguồn chưa được đối chiếu. Tiết lộ tài liệu này ra ngoài được coi là tác động đáng kể. Phân loại sự kiện hiện tại.

## C11

Trong diễn tập, một tiến trình định xóa dữ liệu phục vụ công việc quan trọng. Bản giám sát và snapshot được kiểm trong toàn bộ khoảng thử nghiệm xác nhận kiểm soát đã chặn trước lần ghi đầu tiên, dữ liệu không đổi. Theo thiết kế diễn tập, nếu tiến trình được thực thi thì dữ liệu quan trọng sẽ bị mất và công việc dừng. Phân loại sự kiện.

## C12

Hệ thống cảnh báo một lượt đăng nhập lạ. Chưa đối chiếu được người dùng có được phép hay không, tài sản phiên đó truy cập, hoặc thay đổi sau đăng nhập. Người trực cho rằng “chắc đã bị chặn” nhưng chưa nêu nguồn kiểm chứng. Phân loại sự kiện với thông tin đang có.
