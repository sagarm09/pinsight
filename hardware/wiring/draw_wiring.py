from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

out = Path(__file__).resolve().parent
fig, ax = plt.subplots(figsize=(14,8), dpi=150)
fig.patch.set_facecolor('#0b1420'); ax.set_facecolor('#0b1420')
ax.set_xlim(0,14); ax.set_ylim(0,8); ax.axis('off')

def box(x,y,w,h,title,sub,edge='#54dfca'):
    p=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.08,rounding_size=0.16',linewidth=1.8,edgecolor=edge,facecolor='#142535')
    ax.add_patch(p)
    ax.text(x+w/2,y+h*0.68,title,ha='center',va='center',color='#eaf7ff',fontsize=11,weight='bold')
    ax.text(x+w/2,y+h*0.34,sub,ha='center',va='center',color='#a9c3d3',fontsize=8,wrap=True)

box(5.1,2.55,3.8,2.8,'ESP32-WROOM-32','30-pin DevKit V1\n5 V Micro-USB input')
box(0.6,5.25,3.1,1.45,'GY-521 MPU6050','3.3 V · I²C address 0x68')
box(10.3,5.25,3.1,1.45,'SSD1306 OLED','0.96 in · I²C address 0x3C')
box(0.6,0.85,3.1,1.45,'MARK button','GPIO32 → switch → GND')
box(10.3,0.85,3.1,1.45,'CLEAR button','GPIO33 → switch → GND')
box(5.1,6.1,3.8,1.1,'Phone / Browser Host','BLE events · camera · GPS · display',edge='#67a8ff')
# I2C links
ax.plot([3.7,5.1],[5.95,4.7],color='#f6c75c',lw=2.5); ax.text(4.15,5.35,'SDA 21',color='#f6c75c',fontsize=9,rotation=-30)
ax.plot([3.7,5.1],[5.55,4.35],color='#7ab7ff',lw=2.5); ax.text(4.18,4.75,'SCL 22',color='#7ab7ff',fontsize=9,rotation=-30)
ax.plot([8.9,10.3],[4.35,5.55],color='#f6c75c',lw=2.5); ax.text(9.5,4.72,'SDA 21',color='#f6c75c',fontsize=9,rotation=30)
ax.plot([8.9,10.3],[4.7,5.95],color='#7ab7ff',lw=2.5); ax.text(9.55,5.35,'SCL 22',color='#7ab7ff',fontsize=9,rotation=30)
# button lines
ax.plot([3.7,5.1],[1.6,3.0],color='#ff8c8c',lw=2.3); ax.text(4.12,2.25,'GPIO32',color='#ffaaaa',fontsize=9,rotation=35)
ax.plot([8.9,10.3],[3.0,1.6],color='#ff8c8c',lw=2.3); ax.text(9.35,2.25,'GPIO33',color='#ffaaaa',fontsize=9,rotation=-35)
# BLE line
ax.annotate('',xy=(7.0,5.35),xytext=(7.0,6.1),arrowprops=dict(arrowstyle='<->',lw=2.3,color='#67a8ff'))
ax.text(7.2,5.68,'BLE',color='#86b8ff',fontsize=9)
# power + ground rails
ax.text(7.0,0.32,'COMMON GND · 3V3 TO BOTH I²C MODULES · 5V USB POWERS THE DEVKIT',ha='center',color='#a9c3d3',fontsize=9)
ax.text(0.6,7.55,'PINSIGHT  /  ONE POD WIRING',color='#73f0d0',fontsize=19,weight='bold')
ax.text(0.6,7.15,'Repeat this wiring for Observer A and Observer B. Use the same pin map on both pods.',color='#d9e9f2',fontsize=10)
ax.text(0.6,0.05,'Concept wiring diagram — confirm board pin labels and module voltage requirements before powering.',color='#92a6b8',fontsize=8)
plt.savefig(out/'PinSight_Wiring_Diagram.png',bbox_inches='tight',facecolor=fig.get_facecolor())
