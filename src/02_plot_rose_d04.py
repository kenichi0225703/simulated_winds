import pandas as pd
import numpy as np
import glob
import matplotlib.pyplot as plt
from matplotlib import patheffects
from windrose import WindroseAxes
import math

def plot_wind_rose(df, title, ws, wd):
#def plot_wind_rose(df, title):
    
    font_size = 18
    legend_loc = "lower right"
    #custom_colors = None 
    custom_colors = ["#4682b4","#2e8b57","#ffd700","#ff6347","#dc143c"]
    
    speed = df.iloc[:,ws]
    direction = df.iloc[:,wd]
    #speed = df.iloc[:,2]
    #direction = df.iloc[:,42]

    #plt.figure(figsize=(15, 15))
    ax = WindroseAxes.from_ax()
    ax.bar(direction, speed, normed = True,
           bins = [0,5,10,15,20],opening=0.8, edgecolor="white",
           colors = custom_colors)
    
    max_f = ax._info["table"].sum(axis =0).max()
    y_tick_max = math.ceil(max_f/5)*5
    
    #ax.set_legend(title = "Wind speed(m/s)",loc = legend_loc,
    #              fontsize = font_size)
    legend = ax.legend(loc = legend_loc, bbox_to_anchor=(1.25,1.0))
    for text in legend.get_texts():
        text.set_fontsize(font_size)
    
    legend.set_title(title = "Wind speed (m/s)",prop={"size":font_size})

    #ax.set_title(title, fontsize = font_size)
    #ax.set_yticks(range(5, y_tick_max +1, 5))
    #ax.set_yticklabels([f"{i}%" for i in range(5, y_tick_max +1, 5)],
    #                  fontsize = font_size)
    ax.set_yticks(range(5, 25 +1, 5))
    ax.set_yticklabels([f"{i}%" for i in range(5, 25 +1, 5)],
                      fontsize = font_size)
    plt.tick_params(axis = "both", which="major",labelsize = font_size)
    
    outline_effect = [patheffects.withStroke(linewidth=3, foreground="white")]
    for label in ax.get_yticklabels():
        label.set_path_effects(outline_effect)
        
    plt.tight_layout(rect = [0,0,0.85,1])
    
    plt.savefig("./"+title+".png", bbox_inches = "tight")
    #plt.show()
    plt.close()

# Annaka
df = pd.read_csv("./Annaka_10min_inst_2024-07.csv")
filename_1=['GSI10_JMA_Annaka_d04', 'GSI10_NCEP_Annaka_d04', 'GTOPO30_JMA_Annaka_d04', 'GTOPO30_NCEP_Annaka_d04']

df2 = df.dropna(subset = ['40m Wind Speed (m/s)','40m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_40_10min", 2, 42)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_40", j * 52 + 85, j * 52 + 86)

df2 = df.dropna(subset = ['50m Wind Speed (m/s)','50m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_50_10min", 3, 43)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_50", j * 52 + 87, j * 52 + 88)

df2 = df.dropna(subset = ['60m Wind Speed (m/s)','60m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_60_10min", 4, 44)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_60", j * 52 + 89, j * 52 + 90)

df2 = df.dropna(subset = ['70m Wind Speed (m/s)','70m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_70_10min", 5, 45)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_70", j * 52 + 91, j * 52 + 92)

df2 = df.dropna(subset = ['80m Wind Speed (m/s)','80m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_80_10min", 6, 46)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_80", j * 52 + 93, j * 52 + 94)

df2 = df.dropna(subset = ['90m Wind Speed (m/s)','90m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_90_10min", 7, 47)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_90", j * 52 + 95, j * 52 + 96)

df2 = df.dropna(subset = ['100m Wind Speed (m/s)','100m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_100_10min", 8, 48)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_100", j * 52 + 97, j * 52 + 98)

df2 = df.dropna(subset = ['110m Wind Speed (m/s)','110m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_110_10min", 9, 49)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_110", j * 52 + 99, j * 52 + 100)

df2 = df.dropna(subset = ['120m Wind Speed (m/s)','120m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_120_10min", 10, 50)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_120", j * 52 + 101, j * 52 + 102)

df2 = df.dropna(subset = ['130m Wind Speed (m/s)','130m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_130_10min", 11, 51)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_130", j * 52 + 103, j * 52 + 104)

df2 = df.dropna(subset = ['140m Wind Speed (m/s)','140m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_140_10min", 12, 52)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_140", j * 52 + 105, j * 52 + 106)

df2 = df.dropna(subset = ['150m Wind Speed (m/s)','150m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_150_10min", 13, 53)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_150", j * 52 + 107, j * 52 + 108)

df2 = df.dropna(subset = ['160m Wind Speed (m/s)','160m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_160_10min", 14, 54)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_160", j * 52 + 109, j * 52 + 110)

df2 = df.dropna(subset = ['180m Wind Speed (m/s)','180m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_180_10min", 15, 55)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_180", j * 52 + 111, j * 52 + 112)

df2 = df.dropna(subset = ['200m Wind Speed (m/s)','200m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_200_10min", 16, 56)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_200", j * 52 + 113, j * 52 + 114)

df2 = df.dropna(subset = ['220m Wind Speed (m/s)','220m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_220_10min", 17, 57)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_220", j * 52 + 115, j * 52 + 116)

df2 = df.dropna(subset = ['240m Wind Speed (m/s)','240m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_240_10min", 18, 58)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_240", j * 52 + 117, j * 52 + 118)

df2 = df.dropna(subset = ['260m Wind Speed (m/s)','260m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_260_10min", 19, 59)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_260", j * 52 + 119, j * 52 + 120)

df2 = df.dropna(subset = ['280m Wind Speed (m/s)','280m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_280_10min", 20, 60)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_280", j * 52 + 121, j * 52 + 122)

df2 = df.dropna(subset = ['300m Wind Speed (m/s)','300m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_300_10min", 21, 61)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_300", j  * 52 + 123, j * 52 + 124)


# Tsurumi
df = pd.read_csv("./Tsurumi_10min_inst_2024-07.csv")
filename_1=['GSI10_JMA_Tsurumi_d04', 'GSI10_NCEP_Tsurumi_d04', 'GTOPO30_JMA_Tsurumi_d04', 'GTOPO30_NCEP_Tsurumi_d04']

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 40m','Wind Direction (deg) at 40m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_40_10min", 19, 41)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_40", j * 22 + 55, j * 22 + 56)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 50m','Wind Direction (deg) at 50m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_50_10min", 18, 40)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_50", j * 22 + 57, j * 22 + 58)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 55m','Wind Direction (deg) at 55m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_55_10min", 17, 39)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 60m','Wind Direction (deg) at 60m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_60_10min", 16, 38)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_60", j * 22 + 59, j * 22 + 60)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 80m','Wind Direction (deg) at 80m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_80_10min", 15, 37)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_80", j * 22 + 61, j * 22 + 62)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 100m','Wind Direction (deg) at 100m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_100_10min", 14, 36)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_100", j * 22 + 63, j * 22 + 64)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 120m','Wind Direction (deg) at 120m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_120_10min", 13, 35)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_120", j * 22 + 65, j * 22 + 66)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 140m','Wind Direction (deg) at 140m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_140_10min", 12, 34)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_140", j * 22 + 67, j * 22 + 68)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 160m','Wind Direction (deg) at 160m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_160_10min", 11, 33)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_160", j * 22 + 69, j * 22 + 70)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 180m','Wind Direction (deg) at 180m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_180_10min", 10, 32)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_180", j * 22 + 71, j * 22 + 72)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 200m','Wind Direction (deg) at 200m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_200_10min", 9, 31)

for j in range(0, 4):
    plot_wind_rose(df2, filename_1[j] + "_LiDAR_200", j * 22 + 73, j * 22 + 74)


