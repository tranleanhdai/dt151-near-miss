# Schema dữ liệu bám Table 1

Nguồn conceptual taxonomy: Ebert et al. (2025), DOI 10.1093/cybsec/tyaf019, Table 1. Dữ liệu quan sát là tự soạn, **không phải corpus gốc hoặc sự kiện thật**.

| Trường | Kiểu | Ý nghĩa |
|---|---|---|
| event_id | string unique | Seed + archetype + replica |
| archetype_id | string | Một trong 27 cốt truyện, đơn vị đa dạng nội dung thực sự |
| seed / replica | integer | Seed sinh và chỉ số bản lặp nhẹ |
| title / description | string | Nội dung synthetic tự soạn bằng tiếng Việt |
| operational_category | slug | Nhóm trong ứng dụng, tách khỏi taxonomy của paper |
| observation_focus | enum | actor/source/event/weakness/condition/impact, annotation của người soạn |
| significant_impact_possible | boolean/null | Có khả năng tác động lớn; null là chưa rõ |
| significant_impact_occurred | boolean/null | Tác động lớn đã xảy ra; null là chưa rõ |
| expected_primary_entity | enum | Nhãn trọng tâm mong đợi, không phải expert gold label |
| source_type | author_created_synthetic | Nguồn dữ liệu |
| paper_reference | string | DOI và Table 1, nguồn khái niệm chứ không phải nguồn bản ghi |
| generator_version | string | Phiên bản dữ liệu |
| occurred_at | ISO UTC | Thời điểm giả định cố định trong quá khứ |
| feedback_condition | enum | acknowledgement_only/internal_only/meaningful_public |
| planned_delay_seconds | integer | 1800/7200/86400 do DT151 giả định, không quan sát |
| delay_source | string | Nhãn nhắc rằng delay không lấy từ paper |

JSON giữ boolean/null nguyên dạng. Trong CSV, True/False là chuỗi biểu diễn boolean; ô trống là unknown. Không dùng bool('False') khi nhập CSV. Runner đọc JSON để tránh nhầm kiểu.

File kết quả `definition_checks.csv` có nhãn kỳ vọng, nhãn quy tắc, độ khớp và route. `application_checks.csv` có accepted, token_available, lookup_ok, feedback public/internal, thời gian thực đo và thời gian giả định tách biệt, trạng thái cuối và history_count. Token thô không được xuất.
