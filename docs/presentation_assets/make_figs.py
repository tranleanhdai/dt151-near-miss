import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

OUT = Path(sys.argv[1])
ROOT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

# ---------- Slide 6: architecture, template style (ratio 2.941) ----------
W, H = 2941, 1000
fig = plt.figure(figsize=(W / 200, H / 200), dpi=200)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')
plt.rcParams['font.family'] = 'Times New Roman'
bw, bh = 800, 260
cols = [70, 1070, 2070]
rows = [40, 680]
boxes = {
    (0, 0): ('Người báo cáo', 'Biểu mẫu A/B, không cần tài khoản'),
    (1, 0): ('Django tiếp nhận', 'Kiểm tra đầu vào, CSRF, mã băm'),
    (2, 0): ('SQLite', 'Báo cáo, phản hồi, lịch sử'),
    (0, 1): ('Tra cứu bằng mã', 'Trạng thái, phản hồi công khai'),
    (1, 1): ('Dashboard xử lý', 'Phân loại M0 → M1 → M2'),
    (2, 1): ('Học hỏi từ sự cố', 'Nguyên nhân, biện pháp, bài học'),
}
for (c, r), (title, sub) in boxes.items():
    x, y = cols[c], rows[r]
    ax.add_patch(Rectangle((x, y), bw, bh, fill=False, lw=2.2, ec='black'))
    ax.text(x + bw / 2, y + 95, title, ha='center', va='center', fontsize=21, fontweight='bold')
    ax.text(x + bw / 2, y + 185, sub, ha='center', va='center', fontsize=17)


def arrow(pts):
    for a, b in zip(pts[:-2], pts[1:-1]):
        ax.plot([a[0], b[0]], [a[1], b[1]], color='black', lw=2.2)
    ax.add_patch(FancyArrowPatch(pts[-2], pts[-1], arrowstyle='-|>', mutation_scale=26, lw=2.2, color='black',
                                 shrinkA=0, shrinkB=0))


my = rows[0] + bh / 2
arrow([(cols[0] + bw, my), (cols[1], my)])
arrow([(cols[1] + bw, my), (cols[2], my)])
# SQLite -> Dashboard
arrow([(cols[2] + 250, rows[0] + bh), (cols[2] + 250, 520), (cols[1] + bw / 2, 520), (cols[1] + bw / 2, rows[1])])
# Dashboard -> learning
ly = rows[1] + bh / 2
arrow([(cols[1] + bw, ly), (cols[2], ly)])
# Dashboard -> lookup (feedback)
arrow([(cols[1], ly), (cols[0] + bw, ly)])
ax.text((cols[0] + bw + cols[1]) / 2, ly - 25, 'Phản hồi', ha='center', fontsize=17)
# lookup -> reporter (supplement info)
arrow([(cols[0] + bw / 2, rows[1]), (cols[0] + bw / 2, rows[0] + bh)])
ax.text(cols[0] + bw / 2 + 20, 470, 'Mã tra cứu', ha='left', fontsize=17)
fig.savefig(OUT / 'arch.png', dpi=200, facecolor='white')
plt.close(fig)

# ---------- Slide 8: reproduction chart (ratio 1.956) ----------
VI = {'Case-focused': 'Học từ từng ca', 'Competence': 'Năng lực', 'Confidentiality': 'Bảo mật',
      'Ease of use': 'Dễ sử dụng', 'Feedback': 'Phản hồi', 'Impunity': 'Không trừng phạt',
      'Independence': 'Độc lập', 'Integration': 'Tích hợp', 'Management support': 'Hỗ trợ quản lý',
      'Shared ownership and accountability': 'Trách nhiệm chung', 'Speed and adaptivity': 'Tốc độ, thích nghi',
      'Standardization': 'Chuẩn hóa', 'System orientation': 'Định hướng hệ thống', 'Voluntariness': 'Tự nguyện'}
rows_ = list(csv.DictReader((ROOT / 'literature/original_corpus/theme_comparison.csv').open(encoding='utf-8-sig')))
labels = [VI[r['theme']] for r in rows_]
shared = [int(r['shared_links']) for r in rows_]
missing = [int(r['published_links_not_yet_recovered']) for r in rows_]
extra = [int(r['additional_links']) for r in rows_]
plt.rcParams['font.family'] = 'Calibri'
fig, ax = plt.subplots(figsize=(8.8, 4.5), dpi=200)
y = range(len(labels))
ax.barh(y, shared, color='#002060', label=f'Trùng với tác giả ({sum(shared)})')
ax.barh(y, missing, left=shared, color='#C00000', label=f'Tác giả có, chưa tìm lại ({sum(missing)})')
ax.barh(y, extra, left=[a + b for a, b in zip(shared, missing)], color='#9DC3E6', label=f'Ghi nhận bổ sung ({sum(extra)})')
ax.set_yticks(list(y)); ax.set_yticklabels(labels, fontsize=12); ax.invert_yaxis()
ax.set_xlabel('Số tài liệu có liên kết với chủ đề (11 tài liệu đã đọc toàn văn)', fontsize=12)
ax.tick_params(axis='x', labelsize=12)
for s in ['top', 'right']:
    ax.spines[s].set_visible(False)
ax.grid(axis='x', color='#DDDDDD'); ax.set_axisbelow(True)
ax.legend(loc='upper center', bbox_to_anchor=(0.45, -0.13), ncol=3, fontsize=11, frameon=False)
fig.tight_layout()
fig.savefig(OUT / 'reproduction.png', dpi=200, facecolor='white')
plt.close(fig)
print('ok')
