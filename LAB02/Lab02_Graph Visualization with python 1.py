import matplotlib.pyplot as plt

def generate_production_dashboard(hours, temps, lines, outputs, dt_reasons, dt_mins):
# สร้าง Canvas สำหรับ 3 กราฟ
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# ----------------------------------------------------
# Subplot 1: Line Chart (axes[0])
# TODO: พล็อต Line chart อุณหภูมิ และเส้นควบคุมอุณหภูมิ

# ----------------------------------------------------
# Subplot 2: Bar Chart (axes[1])
# TODO: พล็อต Bar chart เปรียบเทียบผลผลิต และใส่ Data Labels

# ----------------------------------------------------
# Subplot 3: Pie Chart (axes[2])
# TODO: คำนวณหา index ของค่าสูงสุดเพื่อสร้าง list สำหรับ explode แล้วพล็อต Pie chart

plt.tight_layout()
plt.show()
