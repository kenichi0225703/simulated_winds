- The "obs_calc_data_d01-03" folder contains the calculation results of WRF Domains 1 to 3, along with the corresponding hourly meteorological observation data. (All values are instantaneous.)
- The "obs_calc_data_d04" folder contains the calculation results of WRF Domain 4, along with the corresponding 10-minute meteorological observation data. (All values are instantaneous.)


The file "Annaka_1hour_inst_2024-07.csv" and "Annaka_10min_inst_2024-07.csv" contains the following data:
- Columns B to AO represent meteorological observations. These columns show the wind direction and wind speed measured by LiDAR at each observation height.
- Columns to the right of AQ contain the WRF simulation results.

The file "Tsurumi_1hour_inst_2024-07.csv" and "Tsurumi_10min_inst_2024-07.csv" contains the following data:
- Columns B to W represent meteorological observations. These columns show the wind direction and wind speed measured by LiDAR at each observation height.
- Columns to the right of Y contain the WRF simulation results.


The columns of WRF simulation results are named according to the following rule:
"ElevationData_MeteorologicalReanalysis_Location_WRFDomain_CorrespondingLiDARdata_Variable"

For example, in the column name "GSI10_JMA_Annaka_d01_LiDAR_40_WS":
- GSI10 indicates the elevation dataset used (GSI-10),
- JMA indicates that JMA reanalysis data were used,
- Annaka refers to the location,
- d01 represents WRF Domain 1,
- LiDAR_40 indicates that data corresponding to the 40 m LiDAR observation height, and
- WS denotes wind speed (while WD denote wind direction).


- The "wrfout_for_windvelocity" was used to create the spatial distribution of wind using "06_wind_velocity.ncl" within the "src" directory.