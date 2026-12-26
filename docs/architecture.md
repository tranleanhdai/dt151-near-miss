# Kiến trúc và quyết định triển khai

```mermaid
flowchart LR
    U[Người báo cáo] --> F[Form A hoặc B]
    F --> V[CSRF + Rate limit + Validation]
    V --> S[Report service / transaction]
    S --> D[(SQLite local)]
    S --> T[Mã B một lần]
    U --> L[Lookup POST]
    L --> H[SHA-256 + Rate limit]
    H --> D
    A[Analyst đăng nhập và có quyền] --> W[Workflow + Feedback]
    W --> D
    D --> B[Lookup B chỉ phản hồi public]
    E[Runner synthetic] --> I[Test client + DB thí nghiệm riêng]
    I --> R[Raw CSV/JSON → Statistics → PNG]
```

## Quan hệ dữ liệu

```mermaid
erDiagram
    TaxonomyCategory ||--o{ NearMissReport : classifies
    NearMissReport ||--o{ ReportFeedback : receives
    NearMissReport ||--o{ ReportStatusHistory : records
    ExperimentRun ||--o{ ExperimentResult : contains
```

`UsabilityResponse` độc lập với báo cáo: không nối participant_code với lookup token. `RateLimitBucket` tách khỏi report, chỉ giữ HMAC tạm và counter. `public_id` UUID không phải mã truy cập. Report feedback chứa phân loại acknowledgement/meaningful và public/internal. Token plaintext chỉ có trong bộ nhớ và response thành công B.

## Phân lớp

- `reports/forms.py`: validator và hướng dẫn theo phiên bản. Cùng validator A/B để không đánh tráo hiệu quả giao diện bằng quy tắc khác nhau.
- `reports/services.py`: tạo báo cáo, hash, rate limit, thay đổi trạng thái trong transaction, tính metrics vận hành.
- `reports/views.py`: HTTP công khai, không trả báo cáo theo UUID hoặc ID.
- `dashboard/`: quyền đọc/ghi analyst, chỉ số local và artifact thí nghiệm riêng.
- `experiments/`: sinh dữ liệu, đo tính hợp lệ đầu vào, test client, statistics và chart.
- `scripts/`: cấu hình local, chạy toàn pipeline, kiểm environment/checksum và xuất báo cáo.

## Workflow

Submitted → Under Review → Classified → Action Required → Resolved → Closed. Có thể giữ nguyên trạng thái khi thêm phản hồi; không nhảy bước hoặc quay ngược. Người phụ trách phân loại hoặc đổi mức ưu tiên khi đọc trường hợp. ReportStatusHistory ghi mỗi chuyển tiếp thật. Admin mặc định chỉ đọc báo cáo, yêu cầu dùng dashboard để chuyển trạng thái nhằm không bỏ qua service.

## Quyết định MVP

Django Templates render phía server; JavaScript chỉ hỗ trợ sao chép mã và đếm trường phía trình duyệt. Form vẫn gửi được khi JS tắt. CSS nội bộ giảm phụ thuộc mạng, không analytics hoặc tài nguyên bên thứ ba. SQLite phù hợp demo và thử nghiệm tuần tự; không tuyên bố phù hợp tải production. Không dùng React/Redis/Celery/Docker vì không cần cho phạm vi P0/P1.

DB thí nghiệm được tạo mới mỗi invocation trong experiments/scratch; không flush db.sqlite3 của người dùng. File kết quả được archive trước khi ghi lần chạy mới. Cùng schema và service, nhưng thống kê dashboard vận hành không bị lẫn báo cáo synthetic. Trang experiments đọc tệp kết quả sau khi đăng nhập.
