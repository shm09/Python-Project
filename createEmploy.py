import pandas as pd
import random
from datetime import datetime, timedelta

# إعداد البيانات الأساسية
first_names_male = ['أحمد', 'محمد', 'علي', 'حسين', 'يوسف', 'كريم', 'سعد', 'فهد', 'رامي', 'مازن']
first_names_female = ['سارة', 'ليلى', 'نور', 'هدى', 'مريم', 'رنا', 'جميلة', 'نجلاء', 'سلمى', 'دلال']
last_names = ['عبدالله', 'الشمري', 'الكعبي', 'الهاشمي', 'التميمي', 'الزبيدي', 'الجنابي', 'الطائي', 'الدليمي', 'الراوي']

departments = ['الموارد البشرية', 'المالية', 'تقنية المعلومات', 'التسويق', 'المبيعات']
positions = {
    'الموارد البشرية': ['أخصائي توظيف', 'مدير قسم', 'مساعد إداري'],
    'المالية': ['محاسب', 'مدير مالي', 'محلل مالي'],
    'تقنية المعلومات': ['مبرمج', 'مدير نظم', 'دعم فني'],
    'التسويق': ['مسؤول محتوى', 'مدير تسويق', 'مصمم جرافيك'],
    'المبيعات': ['مندوب مبيعات', 'مدير مبيعات', 'ممثل خدمة العملاء']
}

# توليد بيانات الموظفين
employees = []
for i in range(1, 101):
    gender = random.choice(['ذكر', 'أنثى'])
    first_name = random.choice(first_names_male if gender == 'ذكر' else first_names_female)
    last_name = random.choice(last_names)
    full_name = f"{first_name} {last_name}"
    dept = random.choice(departments)
    job = random.choice(positions[dept])
    hire_date = datetime.today() - timedelta(days=random.randint(100, 2000))
    salary = random.randint(700, 2000)
    email = f"{first_name.lower()}.{last_name.lower()}@company.com"
    phone = f"0770{random.randint(1000000, 9999999)}"

    employees.append({
        'رقم الموظف': i,
        'الاسم الكامل': full_name,
        'الجنس': gender,
        'القسم': dept,
        'الوظيفة': job,
        'تاريخ التوظيف': hire_date.strftime('%Y-%m-%d'),
        'الراتب الشهري': f'{salary} دولار',
        'البريد الإلكتروني': email,
        'رقم الهاتف': phone
    })

# حفظ البيانات في ملف Excel
df = pd.DataFrame(employees)
df.to_excel('بيانات_الموظفين.xlsx', index=False)

print("تم إنشاء ملف Excel بنجاح بدون استخدام Faker.")


