"use strict";
const copyButton = document.getElementById("copy-code");
if (copyButton) copyButton.addEventListener("click", async () => {
  const status = document.getElementById("copy-status");
  try { await navigator.clipboard.writeText(document.getElementById("lookup-code").textContent); status.textContent = "Đã sao chép. Hãy lưu mã ở nơi riêng tư."; }
  catch { status.textContent = "Trình duyệt không cho phép sao chép. Hãy chọn mã và sao chép thủ công."; }
});
const reportForm = document.getElementById("report-form");
const completion = document.getElementById("completion");
if (reportForm && completion) reportForm.addEventListener("input", () => {
  const fields = ["title", "description", "category", "occurred_at", "severity"].map(name => reportForm.elements.namedItem(name));
  const filled = fields.filter(field => field.value.trim() && field.checkValidity()).length;
  completion.textContent = `${filled}/5 trường đã có dữ liệu theo kiểm tra trình duyệt. Máy chủ sẽ kiểm tra lại trước khi lưu.`;
});
