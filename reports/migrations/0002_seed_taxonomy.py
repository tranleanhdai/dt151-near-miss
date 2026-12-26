from django.db import migrations

CATEGORIES = [('phishing', 'Phishing', 'Thư giả mạo được phát hiện trước hậu quả.'), ('suspicious_link', 'Suspicious Link', 'Liên kết đáng ngờ.'), ('unauthorized_access', 'Unauthorized Access Attempt', 'Nỗ lực truy cập ngoài quyền hạn.'), ('misconfiguration', 'Misconfiguration', 'Cấu hình sai có nguy cơ gây hại.'), ('data_exposure', 'Data Exposure Risk', 'Nguy cơ lộ dữ liệu.'), ('suspicious_auth', 'Suspicious Authentication', 'Đăng nhập bất thường.'), ('other', 'Other', 'Quan sát khác cần phân loại.')]

def seed(apps, schema_editor):
    category = apps.get_model('reports', 'TaxonomyCategory')
    for slug, name, description in CATEGORIES:
        category.objects.get_or_create(slug=slug, defaults={'name': name, 'description': description})

class Migration(migrations.Migration):
    dependencies = [('reports', '0001_initial')]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
