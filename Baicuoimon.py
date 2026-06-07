import json
import os

DATA_FILE = "data.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def save_data(students):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(students, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(f"Loi khi luu du lieu: {e}")


def calculate_grade(dtb):
    match dtb:
        case _ if dtb < 5.0:
            return "Yeu"
        case _ if dtb < 7.0:
            return "Trung Binh"
        case _ if dtb < 8.0:
            return "Kha"
        case _:
            return "Gioi"


def get_valid_score(subject_name):
    while True:
        try:
            score = float(input(f"Nhap diem {subject_name}: "))
            if 0 <= score <= 10:
                return score
            print("[CANH BAO] Diem phai nam trong khoan tu 0 den 10!")
        except ValueError:
            print("[LOI] Vui long nhap mot so hop le!")


def display_students(students):
    if not students:
        print("\n[THONG BAO] Danh sach sinh vien hien dang rong.")
        return

    print("\n" + "=" * 85)
    print(
        f"{'Ma SV':<10} | {'Ho va Ten':<25} | {'Toan':<5} | {'Ly':<5} | {'Hoa':<5} | {'Diem TB':<8} | {'Xep loai':<10}"
    )
    print("=" * 85)
    for sv in students:
        print(
            f"{sv['ma_sv']:<10} | {sv['ten']:<25} | {sv['toan']:<5.1f} | {sv['ly']:<5.1f} | {sv['hoa']:<5.1f} | {sv['diem_tb']:<8.2f} | {sv['xep_loai']:<10}"
        )
    print("=" * 85)


def add_student(students):
    print("\n--- THEO MOI SINH VIEN ---")
    while True:
        ma_sv = input("Nhap Ma SV: ").strip()
        if not ma_sv:
            print("[CANH BAO] Ma sinh vien khong duoc de trong!")
            continue

        exists = any(sv["ma_sv"].lower() == ma_sv.lower() for sv in students)
        if exists:
            print("[CANH BAO] Ma SV nay da ton tai! Vui long nhap ma khac.")
        else:
            break

    ten = input("Nhap Ho Ten sinh vien: ").strip()
    toan = get_valid_score("Toan")
    ly = get_valid_score("Ly")
    hoa = get_valid_score("Hoa")

    diem_tb = (toan + ly + hoa) / 3
    xep_loai = calculate_grade(diem_tb)

    new_sv = {
        "ma_sv": ma_sv,
        "ten": ten,
        "toan": toan,
        "ly": ly,
        "hoa": hoa,
        "diem_tb": diem_tb,
        "xep_loai": xep_loai,
    }

    students.append(new_sv)
    save_data(students)
    print(f"[THANH CONG] Da them sinh vien {ten} (Ma: {ma_sv})")


def update_student(students):
    print("\n--- CAP NHAT THONG TIN SINH VIEN ---")
    ma_sv = input("Nhap Ma SV can sua: ").strip()

    found_sv = None
    for sv in students:
        if sv["ma_sv"].lower() == ma_sv.lower():
            found_sv = sv
            break

    if not found_sv:
        print("[LOI] Khong tim thay sinh vien co ma vua nhap.")
        return

    print(f"[THONG BAO] Tim thay sinh vien: {found_sv['ten']}")
    print("Nhap lai diem so moi:")
    found_sv["toan"] = get_valid_score("Toan")
    found_sv["ly"] = get_valid_score("Ly")
    found_sv["hoa"] = get_valid_score("Hoa")

    found_sv["diem_tb"] = (
        found_sv["toan"] + found_sv["ly"] + found_sv["hoa"]
    ) / 3
    found_sv["xep_loai"] = calculate_grade(found_sv["diem_tb"])

    save_data(students)
    print(
        f"[THANH CONG] Da cap nhat thong tin cho sinh vien {found_sv['ten']}."
    )


def delete_student(students):
    print("\n--- XOA SINH VIEN ---")
    ma_sv = input("Nhap Ma SV can xoa: ").strip()

    found_sv = None
    for sv in students:
        if sv["ma_sv"].lower() == ma_sv.lower():
            found_sv = sv
            break

    if not found_sv:
        print("[LOI] Khong tim thay sinh vien co ma vua nhap.")
        return

    confirm = (
        input(f"[XAC NHAN] Ban co chac muon xoa SV '{found_sv['ten']}'? (Y/N): ")
        .strip()
        .lower()
    )
    if confirm == "y":
        students.remove(found_sv)
        save_data(students)
        print("[THANH CONG] Da xoa sinh vien.")
    else:
        print("[HUY] Da huy thao tac xoa.")


def search_student(students):
    print("\n--- TIM KIEM SINH VIEN ---")
    keyword = input("Nhap Ma SV hoac Ten can tim: ").strip().lower()

    results = []
    for sv in students:
        if keyword in sv["ma_sv"].lower() or keyword in sv["ten"].lower():
            results.append(sv)

    if results:
        print(f"[KET QUA] Tim thay {len(results)} sinh vien phu hop:")
        display_students(results)
    else:
        print("[THONG BAO] Khong tim thay sinh vien nao khop voi tu khoa.")


def sort_students(students):
    if not students:
        print("\n[LOI] Danh sach trong, khong the sap xep.")
        return

    print("\n--- SAP XEP DANH SACH ---")
    print("1. Diem TB giam dan")
    print("2. Ten tang dan (A-Z)")
    choice = input("Chon kieu sap xep (1 hoac 2): ").strip()

    match choice:
        case "1":
            sorted_list = sorted(students, key=lambda x: x["diem_tb"], reverse=True)
            print("\n--- DANH SACH SAU KHI SAP XEP THEO DIEM TB GIAM DAN ---")
            display_students(sorted_list)
        case "2":
            sorted_list = sorted(students, key=lambda x: x["ten"].split()[-1])
            print("\n--- DANH SACH SAU KHI SAP XEP THEO TEN (A-Z) ---")
            display_students(sorted_list)
        case _:
            print("[CANH BAO] Lua chon khong hop le!")


def statistic_students(students):
    print("\n--- THONG KE HOC LUC ---")
    thong_ke = {"Gioi": 0, "Kha": 0, "Trung Binh": 0, "Yeu": 0}

    for sv in students:
        xl = sv["xep_loai"]
        if xl in thong_ke:
            thong_ke[xl] += 1

    total = len(students)
    print(f"Tong so sinh vien: {total}")
    for loai, so_luong in thong_ke.items():
        ty_le = (so_luong / total * 100) if total > 0 else 0
        print(f" - Loai {loai:<10}: {so_luong} sinh vien ({ty_le:.1f}%)")


def find_max_min_dtb(students):
    if not students:
        print("\n[LOI] Danh sach trong.")
        return

    print("\n--- SINH VIEN CO DIEM TB CAO NHAT / THAP NHAT ---")

    max_dtb = max(sv["diem_tb"] for sv in students)
    min_dtb = min(sv["diem_tb"] for sv in students)

    max_students = [sv for sv in students if sv["diem_tb"] == max_dtb]
    min_students = [sv for sv in students if sv["diem_tb"] == min_dtb]

    print(f"\nDiem TB cao nhat la: {max_dtb:.2f}")
    for sv in max_students:
        print(f" - {sv['ten']} (Ma SV: {sv['ma_sv']})")

    print(f"\nDiem TB thap nhat la: {min_dtb:.2f}")
    for sv in min_students:
        print(f" - {sv['ten']} (Ma SV: {sv['ma_sv']})")


def main():
    students = load_data()

    while True:
        print("\n" + "*" * 15 + " MENU QUAN LY SINH VIEN " + "*" * 15)
        print("1. Hien thi danh sach sinh vien")
        print("2. Them moi sinh vien")
        print("3. Cap nhat thong tin sinh vien")
        print("4. Xoa sinh vien")
        print("5. Tim kiem sinh vien")
        print("6. Sap xep danh sach sinh vien")
        print("7. Thong ke diem TB (Theo hoc luc)")
        print("8. Liet ke sinh vien co diem TB cao nhat / thap nhat")
        print("9. Thoat chuong trinh")
        print("*" * 54)

        choice = input("Chon chuc nang (1-9): ").strip()

        match choice:
            case "1":
                display_students(students)
            case "2":
                add_student(students)
            case "3":
                update_student(students)
            case "4":
                delete_student(students)
            case "5":
                search_student(students)
            case "6":
                sort_students(students)
            case "7":
                statistic_students(students)
            case "8":
                find_max_min_dtb(students)
            case "9":
                print("\nCam on ban da su dung chuong trinh. Tam biet!")
                break
            case _:
                print("[CANH BAO] Lua chon khong hop le, vui long chon lai!")


if __name__ == "__main__":
    main()
