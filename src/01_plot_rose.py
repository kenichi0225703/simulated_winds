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
df = pd.read_csv("./Annaka_1hour_inst_2024-07.csv")
filename_1=['GSI10_JMA_Annaka_d0', 'GIS10_NCEP_Annaka_d0', 'GTOPO30_JMA_Annaka_d0', 'GTOPO30_NCEP_Annaka_d0']

df2 = df.dropna(subset = ['40m Wind Speed (m/s)','40m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_40", 2, 42)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_40", (i + j * 3) * 52 + 33, (i + j * 3) * 52 + 34)

df2 = df.dropna(subset = ['50m Wind Speed (m/s)','50m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_50", 3, 43)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_50", (i + j * 3) * 52 + 35, (i + j * 3) * 52 + 36)

df2 = df.dropna(subset = ['60m Wind Speed (m/s)','60m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_60", 4, 44)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_60", (i + j * 3) * 52 + 37, (i + j * 3) * 52 + 38)

df2 = df.dropna(subset = ['70m Wind Speed (m/s)','70m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_70", 5, 45)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_70", (i + j * 3) * 52 + 39, (i + j * 3) * 52 + 40)

df2 = df.dropna(subset = ['80m Wind Speed (m/s)','80m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_80", 6, 46)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_80", (i + j * 3) * 52 + 41, (i + j * 3) * 52 + 42)

df2 = df.dropna(subset = ['90m Wind Speed (m/s)','90m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_90", 7, 47)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_90", (i + j * 3) * 52 + 43, (i + j * 3) * 52 + 44)

df2 = df.dropna(subset = ['100m Wind Speed (m/s)','100m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_100", 8, 48)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_100", (i + j * 3) * 52 + 45, (i + j * 3) * 52 + 46)

df2 = df.dropna(subset = ['110m Wind Speed (m/s)','110m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_110", 9, 49)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_110", (i + j * 3) * 52 + 47, (i + j * 3) * 52 + 48)

df2 = df.dropna(subset = ['120m Wind Speed (m/s)','120m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_120", 10, 50)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_120", (i + j * 3) * 52 + 49, (i + j * 3) * 52 + 50)

df2 = df.dropna(subset = ['130m Wind Speed (m/s)','130m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_130", 11, 51)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_130", (i + j * 3) * 52 + 51, (i + j * 3) * 52 + 52)

df2 = df.dropna(subset = ['140m Wind Speed (m/s)','140m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_140", 12, 52)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_140", (i + j * 3) * 52 + 53, (i + j * 3) * 52 + 54)

df2 = df.dropna(subset = ['150m Wind Speed (m/s)','150m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_150", 13, 53)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_150", (i + j * 3) * 52 + 55, (i + j * 3) * 52 + 56)

df2 = df.dropna(subset = ['160m Wind Speed (m/s)','160m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_160", 14, 54)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_160", (i + j * 3) * 52 + 57, (i + j * 3) * 52 + 58)

df2 = df.dropna(subset = ['180m Wind Speed (m/s)','180m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_180", 15, 55)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_180", (i + j * 3) * 52 + 59, (i + j * 3) * 52 + 60)

df2 = df.dropna(subset = ['200m Wind Speed (m/s)','200m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_200", 16, 56)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_200", (i + j * 3) * 52 + 61, (i + j * 3) * 52 + 62)

df2 = df.dropna(subset = ['220m Wind Speed (m/s)','220m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_220", 17, 57)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_220", (i + j * 3) * 52 + 63, (i + j * 3) * 52 + 64)

df2 = df.dropna(subset = ['240m Wind Speed (m/s)','240m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_240", 18, 58)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_240", (i + j * 3) * 52 + 65, (i + j * 3) * 52 + 66)

df2 = df.dropna(subset = ['260m Wind Speed (m/s)','260m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_260", 19, 59)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_260", (i + j * 3) * 52 + 67, (i + j * 3) * 52 + 68)

df2 = df.dropna(subset = ['280m Wind Speed (m/s)','280m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_280", 20, 60)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_280", (i + j * 3) * 52 + 69, (i + j * 3) * 52 + 70)

df2 = df.dropna(subset = ['300m Wind Speed (m/s)','300m Wind Direction (deg)'])
plot_wind_rose(df2, "Annaka_LiDAR_300", 21, 61)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_300", (i + j * 3) * 52 + 71, (i + j * 3) * 52 + 72)


# Tsurumi
df = pd.read_csv("./Tsurumi_1hour_inst_2024-07.csv")
filename_1=['GSI10_JMA_Tsurumi_d0', 'GSI10_NCEP_Tsurumi_d0', 'GTOPO30_JMA_Tsurumi_d0', 'GTOPO30_NCEP_Tsurumi_d0']

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 40m','Wind Direction (deg) at 40m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_40", 19, 41)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_40", (i + j * 3) * 22 + 33, (i + j * 3) * 22 + 34)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 50m','Wind Direction (deg) at 50m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_50", 18, 40)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_50", (i + j * 3) * 22 + 35, (i + j * 3) * 22 + 36)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 55m','Wind Direction (deg) at 55m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_55", 17, 39)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 60m','Wind Direction (deg) at 60m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_60", 16, 38)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_60", (i + j * 3) * 22 + 37, (i + j * 3) * 22 + 38)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 80m','Wind Direction (deg) at 80m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_80", 15, 37)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_80", (i + j * 3) * 22 + 39, (i + j * 3) * 22 + 40)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 100m','Wind Direction (deg) at 100m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_100", 14, 36)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_100", (i + j * 3) * 22 + 41, (i + j * 3) * 22 + 42)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 120m','Wind Direction (deg) at 120m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_120", 13, 35)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_120", (i + j * 3) * 22 + 43, (i + j * 3) * 22 + 44)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 140m','Wind Direction (deg) at 140m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_140", 12, 34)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_140", (i + j * 3) * 22 + 45, (i + j * 3) * 22 + 46)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 160m','Wind Direction (deg) at 160m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_160", 11, 33)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_160", (i + j * 3) * 22 + 47, (i + j * 3) * 22 + 48)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 180m','Wind Direction (deg) at 180m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_180", 10, 32)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_180", (i + j * 3) * 22 + 49, (i + j * 3) * 22 + 50)

df2 = df.dropna(subset = ['Horizontal Wind Speed (m/s) at 200m','Wind Direction (deg) at 200m'])
plot_wind_rose(df2, "Tsurumi_LiDAR_200", 9, 31)

for j in range(0, 4):
    for i in range(1, 4):
        plot_wind_rose(df2, filename_1[j] + str(i) + "_LiDAR_200", (i + j * 3) * 22 + 51, (i + j * 3) * 22 + 52)
