import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager as fm

font_name = 'TH Sarabun New'
plt.rcParams['font.family'] = font_name
plt.rcParams['axes.unicode_minus'] = False

#Time-series
hours = ['08:00', '09:00', '10:00', '11:00', '12:00', '13:00', '14:00', '15:00']
temperatures = [148.5, 151.2, 153.0, 155.8, 154.2, 159.6, 158.0, 152.4]

#Machine Comparison
lines = ['Line A', 'Line B', 'Line C', 'Line D']
output_units = [1250, 980, 1420, 1100]

#Downtime Analysis
downtime_reasons = ['Material Shortage', 'Mechanical Jam', 'Sensor Error', 'Changeover','Power Fluctuation']
downtime_minutes = [95, 140, 45, 110, 30]

def generate_production_dashboard(hours, temperatures, lines, output_units, downtime_reasons, downtime_minutes):
# สร้าง Canvas สำหรับ 3 กราฟ
#fig, axes = plt.subplots(1, 3, figsize=(18, 5))
# ----------------------------------------------------
# Subplot 1: Line Chart
    plt.figure(figsize=(8, 5))
    plt.plot(hours , temperatures , marker='o', linestyle='-', color='blue', linewidth=2, label='อุณหภูมิเตาอบ')
    plt.axhline(y=150, color='green', linestyle='--', label='150°C')
    plt.axhline(y=160, color='red', linestyle='--', label='160°C')
    plt.title('แนวโน้มอุณหภูมิเตาอบ' , fontsize=16)
    plt.xlabel('Hours' , fontsize=14)
    plt.ylabel('Temperatures (C)' , fontsize=14)
    plt.ylim(145, 165)
    plt.grid(True, linestyle=':', alpha=0.7)
    plt.legend()
    plt.tight_layout()
# ----------------------------------------------------
# Subplot 2: Bar Chart
    plt.figure(figsize=(10, 6))
    bar = plt.bar(lines, output_units, color='pink', width=0.7, edgecolor='black', alpha=0.8)
    plt.axhline(y=1100, color='red' , linestyle='--', label='Target Line')
    plt.bar_label(bar)
    plt.title('ปริมาณผลผลิตรายสายการผลิต', fontsize=16)
    plt.xlabel('Lines', fontsize=14)
    plt.ylabel('Output (Units)', fontsize=14)
    plt.ylim(0, max(output_units) * 1.1)
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.legend()
    plt.tight_layout()
# ----------------------------------------------------
# Subplot 3: Pie Chart
    plt.figure(figsize=(8 , 6))
    max_index = downtime_minutes.index(max(downtime_minutes))
    explode = [0.1 
               if i == max_index 
               else 0 
               for i in range(len(downtime_minutes))]
    colors = ["#ff5555" , "#e3ff44" , "#2badf8" , "#0edd18" , "#db93f1"]
    plt.pie(downtime_minutes, labels=downtime_reasons, colors=colors, autopct='%.1f%%', explode=explode, startangle=90, pctdistance=0.5, wedgeprops={'edgecolor': 'black', 'linewidth': 1}, textprops={'fontsize': 16})
    plt.title('สัดส่วนสาเหตุ Downtime', fontsize=16)
    plt.axis('equal')
    plt.tight_layout()

    plt.show()
   
generate_production_dashboard(hours, temperatures, lines, output_units,downtime_reasons, downtime_minutes)