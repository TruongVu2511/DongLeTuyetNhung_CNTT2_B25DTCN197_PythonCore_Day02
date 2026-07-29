# Dataset orders:
orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000}
]


def validate_student_info(name, email, phone):
    clean_name = name.strip()
    clean_email = email.strip().lower()
    clean_phone = phone.strip()

    is_email_valid = (
        ("@" in clean_email)
        and (clean_email.count("@") == 1)
        and (clean_email.endswith(".com") or clean_email.endswith(".edu.vn"))
    )

    is_phone_valid = (
        (len(clean_phone) == 10)
        and clean_phone.startswith("0")
        and clean_phone.isdigit()
    )

    return clean_name, clean_email, is_email_valid, clean_phone, is_phone_valid


students = [
    {"id": "SV01", "name": "   Nguyen Van An   ", "email": "an.nguyen@rikkei.edu.vn", "phone": "0987654321"},
    {"id": "SV02", "name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"},
    {"id": "SV03", "name": "Le Hoang Cuong", "email": "cuong@gmail.com", "phone": "09876abcde"},
    {"id": "SV04", "name": "Pham Minh Dung", "email": "dung@gmail.com", "phone": "0355667788"},
]

for sv in students:
    c_name, c_email, email_ok, c_phone, phone_ok = validate_student_info(
        sv["name"], sv["email"], sv["phone"]
    )

    if email_ok and phone_ok:
        print(f"[{sv['id']}] {c_name} | Email: {c_email} | SDT: {c_phone} -> HỒ SƠ HỢP LỆ")
    else:
        reasons = []
        if not email_ok:
            if "@" not in c_email:
                reasons.append("Thiếu @")
                
        if not phone_ok:
            if not c_phone.isdigit():
                reasons.append("SDT chứa chữ")

        print(f"[{sv['id']}] {c_name} | Email: {c_email} | SDT: {c_phone} -> KHÔNG HỢP LỆ ({', '.join(reasons)})")
