branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

revenues = []

for month in range(1, month_count + 1):
    month_data = []

    for branch in range(1, branch_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

        month_data.append(revenue)

    revenues.append(month_data)

for month in range(month_count):
    for branch in range(branch_count):
        print(
            f"Chi nhánh {branch + 1}, tháng {month + 1}: "
            f"{revenues[month][branch]} triệu đồng"
        )