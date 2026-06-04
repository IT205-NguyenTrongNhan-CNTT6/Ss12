saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]


def normalize_account_id(account_id):
    return account_id.strip().upper()


def find_account(account_id):
    account_id = normalize_account_id(account_id)

    for account in saving_accounts:
        if account["account_id"] == account_id:
            return account

    return None


def show_accounts():
    if len(saving_accounts) == 0:
        print("Danh sách sổ tiết kiệm hiện đang trống")
        return

    print("\nDanh sách sổ tiết kiệm:")

    for index, account in enumerate(saving_accounts, start=1):
        print(
            f"{index}. Mã sổ: {account['account_id']} | "
            f"Khách hàng: {account['customer_name']} | "
            f"Số tiền gửi: {account['balance']} | "
            f"Kỳ hạn: {account['term_months']} tháng | "
            f"Lãi suất: {account['interest_rate']}%/năm | "
            f"Trạng thái: {account['status']}"
        )


def create_account():
    account_id = normalize_account_id(
        input("Nhập mã sổ tiết kiệm: ")
    )

    if find_account(account_id):
        print("Mã sổ tiết kiệm đã tồn tại!")
        return

    customer_name = input(
        "Nhập tên khách hàng: "
    ).strip()

    if customer_name == "":
        print("Tên khách hàng không được để trống")
        return

    try:
        balance = int(input("Nhập số tiền gửi: "))
        term_months = int(
            input("Nhập kỳ hạn gửi theo tháng: ")
        )

        if balance <= 0 or term_months <= 0:
            raise ValueError

    except:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    try:
        interest_rate = float(
            input("Nhập lãi suất năm: ")
        )

        if interest_rate <= 0:
            raise ValueError

    except:
        print("Lãi suất không hợp lệ!")
        return

    saving_accounts.append(
        {
            "account_id": account_id,
            "customer_name": customer_name,
            "balance": balance,
            "term_months": term_months,
            "interest_rate": interest_rate,
            "status": "active"
        }
    )

    print("Mở sổ tiết kiệm thành công!")


def update_account():
    account_id = normalize_account_id(
        input("Nhập mã sổ tiết kiệm cần cập nhật: ")
    )

    account = find_account(account_id)

    if not account:
        print("Không tìm thấy mã sổ tiết kiệm!")
        return

    if account["status"] == "closed":
        print(
            "Không thể cập nhật sổ tiết kiệm đã tất toán!"
        )
        return

    customer_name = input(
        "Nhập tên khách hàng mới: "
    ).strip()

    if customer_name == "":
        print("Tên khách hàng không được để trống")
        return

    try:
        balance = int(
            input("Nhập số tiền gửi mới: ")
        )

        term_months = int(
            input("Nhập kỳ hạn mới theo tháng: ")
        )

        if balance <= 0 or term_months <= 0:
            raise ValueError

    except:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    try:
        interest_rate = float(
            input("Nhập lãi suất năm mới: ")
        )

        if interest_rate <= 0:
            raise ValueError

    except:
        print("Lãi suất không hợp lệ!")
        return

    account["customer_name"] = customer_name
    account["balance"] = balance
    account["term_months"] = term_months
    account["interest_rate"] = interest_rate

    print("Cập nhật thành công!")


def close_account():
    account_id = normalize_account_id(
        input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ")
    )

    account = find_account(account_id)

    if not account:
        print("Không tìm thấy mã sổ tiết kiệm")
        return

    account["status"] = "closed"

    print("Tất toán thành công!")


def calculate_interest():
    account_id = normalize_account_id(
        input("Nhập mã sổ tiết kiệm cần tính lãi: ")
    )

    account = find_account(account_id)

    if not account:
        print("Không tìm thấy mã sổ tiết kiệm")
        return

    if account["status"] == "closed":
        print(
            "Không thể thao tác với sổ tiết kiệm đã tất toán"
        )
        return

    interest = (
        account["balance"]
        * account["interest_rate"]
        / 100
        * account["term_months"]
        / 12
    )

    total = account["balance"] + interest

    print(f"Tiền lãi dự kiến: {interest:,.0f}")
    print(f"Tổng tiền nhận: {total:,.0f}")


def check_early_withdraw():
    account_id = normalize_account_id(
        input("Nhập mã sổ tiết kiệm cần kiểm tra: ")
    )

    account = find_account(account_id)

    if not account:
        print("Không tìm thấy mã sổ tiết kiệm")
        return

    if account["status"] == "closed":
        print(
            "Không thể thao tác với sổ tiết kiệm đã tất toán"
        )
        return

    try:
        actual_months = int(
            input("Nhập số tháng thực gửi: ")
        )

        if actual_months <= 0:
            raise ValueError

    except:
        print("Số tháng thực gửi không hợp lệ!")
        return

    if actual_months < account["term_months"]:
        applied_rate = 0.5
        print("Khách hàng rút trước hạn")
    else:
        applied_rate = account["interest_rate"]
        print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")

    interest = (
        account["balance"]
        * applied_rate
        / 100
        * actual_months
        / 12
    )

    total = account["balance"] + interest

    print(f"Lãi suất áp dụng: {applied_rate}%")
    print(f"Tiền lãi thực nhận: {interest:,.0f}")
    print(f"Tổng tiền thực nhận: {total:,.0f}")


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        show_accounts()

    elif choice == "2":
        create_account()

    elif choice == "3":
        update_account()

    elif choice == "4":
        close_account()

    elif choice == "5":
        calculate_interest()

    elif choice == "6":
        check_early_withdraw()

    elif choice == "7":
        print("Thoát chương trình...")
        break

    else:
        print(
            "Lựa chọn không hợp lệ, vui lòng nhập lại"
        )


# Chức năng	Input	Output
# Xem danh sách	Không có	Danh sách sổ tiết kiệm
# Mở sổ mới	account_id, customer_name, balance, term_months, interest_rate	Thêm sổ thành công hoặc thông báo lỗi
# Cập nhật	account_id + thông tin mới	Cập nhật thành công hoặc lỗi
# Tất toán	account_id	Chuyển trạng thái closed
# Tính lãi	account_id	Tiền lãi + tổng tiền
# Rút trước hạn	account_id, số tháng thực gửi	Tiền lãi thực nhận + tổng tiền
# Thoát	7	Kết thúc chương trình