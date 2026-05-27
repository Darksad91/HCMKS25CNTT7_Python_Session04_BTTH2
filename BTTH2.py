total_revenue = 0
number_day = 7
avg_revenue = total_revenue / number_day
day_in = 0

for day in range(1, number_day + 1):
    revenue = int(input(f"Doanh thu ngày {day}: "))
    total_revenue = total_revenue + revenue
    if(revenue >= 5000000):
        day_in += 1

print("Tổng doanh thu của cả tuần: ", total_revenue)
print("Doanh thu trung bình của mỗi ngày: ", avg_revenue)
print("Số ngày đạt doanh thu trên 5000000: ",day_in)
