# Tài liệu tham khảo và nguồn dữ liệu

1. Ebert, N., Schaltegger, T., Ambuehl, B., Geppert, T., Trammell, A., Knieps, M., & Zimmermann, V. (2025). *Learning from safety science: designing incident reporting systems in cybersecurity*. Journal of Cybersecurity, 11(1), tyaf019. https://doi.org/10.1093/cybsec/tyaf019. Toàn văn đã đọc qua https://academic.oup.com/cybersecurity/article/11/1/tyaf019/8238596 ngày 2026-10-11; CC BY 4.0 theo footer xuất bản. Các diễn giải tiếng Việt do DT151 soạn, không được tác giả gốc xác nhận.

2. Tài liệu Word do người dùng cung cấp: `DT151_Master_Prompt_Codex.docx`. Nguồn yêu cầu tính năng và thực nghiệm, không phải bằng chứng nghiên cứu khoa học.

3. Dataset DT151 synthetic generator v1.0.0: `experiments/generate_events.py`; dữ liệu tự soạn, không nhập dữ liệu người thật; manifest/checksum tại `data/manifests/dataset_manifest.json`. Bộ mô phỏng này không phụ thuộc VCDB hoặc VERIS (VCDB chỉ dùng cho kiểm chứng ngoài, mục 9).

4. Bằng chứng thực thi của dự án: `docs/test-results.xml`, `docs/environment.json`, `experiments/raw_results/`, `experiments/processed_results/`, `experiments/results_manifest.json`. Đây là artifact nội bộ, không phải nguồn xuất bản ngoài.

## Nghiên cứu liên quan (bổ sung 15/12/2026, thông tin xuất bản đối chiếu qua Crossref)

5. Mahajan, R. P. (2010). Critical incident reporting and learning. *British Journal of Anaesthesia*, 105(1), 69–75. https://doi.org/10.1093/bja/aeq133. Toàn văn: `literature/incoming/`.

6. Brunsveld-Reinders, A. H., Arbous, M. S., De Vos, R., & De Jonge, E. (2016). Incident and error reporting systems in intensive care: a systematic review of the literature. *International Journal for Quality in Health Care*, 28(1), 2–13. https://doi.org/10.1093/intqhc/mzv100. Toàn văn: `literature/incoming/`.

7. Hamed, M. M. M., & Konstantinidis, S. (2022). Barriers to incident reporting among nurses: a qualitative systematic review. *Western Journal of Nursing Research*, 44(5), 506–523. https://doi.org/10.1177/0193945921999449. Bản accepted version: `literature/incoming/`.

8. Holden, R. J., & Karsh, B.-T. (2007). A review of medical error reporting system design considerations and a proposed cross-level systems research framework. *Human Factors*, 49(2), 257–276. https://doi.org/10.1518/001872007X312487. Toàn văn: `literature/incoming/`.

## Bộ dữ liệu công khai

9. VERIS Community Database (VCDB), Verizon RISK Team. https://github.com/vz-risk/VCDB, commit `2c5d47e91c646725835bc9f7bec5b810627561ad` (09/12/2026), tệp `data/joined/vcdb.json.zip`, SHA-256 `e8a3c7d3…5ef`. Giấy phép CC BY-SA 4.0 (`data/external/vcdb/LICENSE.txt`). Dùng trong `experiments/external_vcdb/` để kiểm chứng ngoài M0/M1; nhãn VCDB chỉ dùng để chấm. Taxonomy DT151 không tuyên bố tuân thủ toàn bộ VERIS.

Các tài liệu NIST được paper dẫn lại không được dự án giả định đã đọc trực tiếp; khi cần phát biểu từ đó phải mở nguồn gốc và cập nhật mục tham khảo.
