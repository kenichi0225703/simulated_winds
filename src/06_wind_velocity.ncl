;----------------------------------------------------------------------
; WRF_me_2.ncl
;
; Concepts illustrated:
;   - Plotting WRF data that's on a Mercator map projection
;   - Using gsn_csm_contour_map to plot WRF-ARW data
;----------------------------------------------------------------------
; This script creates a color contour plot at a specified time and 
; level, using the native Mercator map projection defined on the 
; WRF-ARW file.
;----------------------------------------------------------------------
; These files are loaded by default in NCL V6.2.0 and newer
 load "$NCARG_ROOT/lib/ncarg/nclscripts/csm/gsn_code.ncl"   
 load "$NCARG_ROOT/lib/ncarg/nclscripts/csm/gsn_csm.ncl"   
 load "$NCARG_ROOT/lib/ncarg/nclscripts/csm/contributed.ncl"
 load "$NCARG_ROOT/lib/ncarg/nclscripts/wrf/WRF_contributed.ncl"
 load "$NCARG_ROOT/lib/ncarg/nclscripts/wrf/WRFUserARW.ncl"

begin
;---Open file and read a variable at specified time/level

;   dir    = "/data2/WRF-4.3_mpich141_4/test/em_real/"
;   dir    = "/data1/Model_intel/test/WRFV4.5.2/test/em_real/"
   dir    = "/mnt/qnap_192.168.11.45/WRF_tokyogas1/tokyogas_wrf/"
;   filename = "wrfout_d04_2024-08-02_*"

;   filename = systemfunc (" ls -1 " + dir + "wrfout_d01_2010-*")
;   filename = systemfunc (" ls -1 " + dir + "wrfout_d03_2024-04-01_00:00*")
   filename = systemfunc (" ls -1 " + dir + "wrfout_d04_2024-08-07_10:*")
   
   numFILES = dimsizes(filename)

   do ifil = 0,numFILES-1
;   f      = addfile(dir + filename + ".nc","r")
;   f      = addfile(filename(ifil) + ".nc","r")
    f      = addfile(filename(ifil),"r")
    times  = wrf_user_getvar(f,"times",-1)

    time=0

    height = 40

    hgt = wrf_user_getvar(f,"HGT",0)
    hgt@lat2d = wrf_user_getvar(f,"XLAT",0)   ; latitude/longitude
    hgt@lon2d = wrf_user_getvar(f,"XLONG",0)  ; required for plotting

    u = wrf_user_getvar(f, "ua",0)
    v = wrf_user_getvar(f, "va",0)
    w = wrf_user_getvar(f, "wa",0)
    z = wrf_user_getvar(f, "z", 0)
    ter = wrf_user_getvar(f, "ter", -1)

    z_target = ter + 40.0

;    printVarSummary(z_target)
    printVarSummary(z)

    u_plane = wrf_user_interp_level(u,z,z_target,False)
    v_plane = wrf_user_interp_level(v,z,z_target,False) 

    wspd_40m = sqrt(u_plane^2 + v_plane^2)

   printVarSummary(wspd_40m)

  nt     = 0                 ; select time index to plot
  nl     = 0                 ; select level index to plot

;---Read perturbation geopotential at all times and levels

;  bbb = systemfunc (" echo " + filename(ifil) + "| rev | cut -c 1-19 | rev")
;  bbb = systemfunc (" echo " + filename(ifil) + "| rev | cut -c 1-7 | rev")
  wks = gsn_open_wks("eps","./eps_domain/" + "wind_velocity_d04_0807-1000.eps")

;  gsn_define_colormap(wks,"MPL_viridis")
  gsn_define_colormap(wks,"MPL_rainbow")
  cmap = read_colormap_file("OceanLakeLandSnow")

  res                       = True             ; plot mods desired
  res@mpDataBaseVersion	    = "HighRes"
; res@mpDataSetName         = "Earth..4"
  res@gsnDraw = False
  res@gsnFrame = False
  res@gsnLeftString  = ""   ; 左上タイトルを非表示に
  res@gsnRightString = ""   ; 右上タイトルを非表示に
  res@tiMainString         = ""

;  res@gsnMaximize           = True             ; maximize plot size
;  res@cnFillOn              = False             ; color plot desired
;  res@cnFillPalette         = cmap(2:,:) ; select color map
;  res@cnLinesOn             = True           ; turn off contour lines
;  res@cnLineLabelsOn        = True            ; turn off contour labels
;  res@cnInfoLabelOn      = True    ; turn off info label
;  res@lbBoxLinesOn       = True    ; turn off labelbar box lines

;  res@cnFillMode	    = "MeshFill"
;  res@mpGeophysicalLineColor      = "black" ; polylines color
;  res@mpGeophysicalLineThicknessF = 2.0
;  res@pmLabelBarHeightF = 0.1
;  res@gsLineThicknessF = 1.5    ; polylines thickness

;    res@lbAutoManage = False
;    res@pmLabelBarDisplayMode = "Always"

;  res@pmLabelBarOrthogonalPosF = 0.125
;  res@lbLabelFont   = "times-roman"
;  res@tmYLLabelFont = "times-roman"
;  res@tmXBLabelFont = "times-roman"
;  res@lgLabelFont = "times-roman"
;  res@gsnStringFont = "times-roman"
;  res@lbLabelFontHeightF = 0.02
;  res@tmYLLabelFontHeightF = 0.02
;  res@tmXBLabelFontHeightF = 0.02
;  res@pmTickMarkDisplayMode  = "Always"         ; Nicer tickmark labels
;  res@tmYROn = False
;  res@tmXTOn = False
;   res@pmTickMarkZone = 2
;;   res@mpGridAndLimbOn        = True             ; Turn on lat/lon grid

;  res@gsnLeftString = "Terrain height"
;  res@gsnRightString = "m"


;  mnmxint = nice_mnmxintvl( min(hgt), max(hgt), 18, False)
;  res@cnLevelSelectionMode = "ManualLevels"
;  res@cnMinLevelValF       = 0.
;  res@cnMaxLevelValF       = mnmxint(1)
;  res@cnLevelSpacingF      = mnmxint(2)/8.   ; Increase the number of levels 
                                             ; by choosing a smaller spacing.


;  res@cnMinLevelValF       = 0.
;  res@cnMaxLevelValF       = 2200
;  res@cnLevelSpacingF      = 50

;  res@gsnAddCyclic         = False           ; don't add longitude cyclic point
  res@tfDoNDCOverlay        = True

;---Zoom in on map
;  res@mpMinLatF     = min(hgt@lat2d)
;  res@mpMaxLatF     = max(hgt@lat2d)
;  res@mpMinLonF     = min(hgt@lon2d)
;  res@mpMaxLonF     = max(hgt@lon2d)

;  print(min(hgt@lat2d))
;  print(max(hgt@lat2d))
;  print(min(hgt@lon2d))
;  print(max(hgt@lon2d)) 

;  res@mpLimitMode = "LatLon"
;  res@mpMinLatF     = 35.22501
;  res@mpMaxLatF     = 36.69029
;  res@mpMinLonF     = 138.7668
;  res@mpMaxLonF     = 140.8968


;  res@mpFillOn             = True
;  res@mpOceanFillColor     = "LightBlue"
;  res@mpLandFillColor      = "transparent"
;  res@mpFillDrawOrder      = "PostDraw"

;  res@pmTickMarkDisplayMode       = "Always"
;  res@mpGeophysicalLineThicknessF = 2

;  res@tfDoNDCOverlay = True
;;  plot = gsn_csm_contour_map(wks,hgt,res)

  tf_res = res
  tf_res@cnFillOn             = True  
  tf_res@cnLevelSelectionMode = "ExplicitLevels"
;  tf_res@cnLevels             = fspan(0,6,61)
  tf_res@cnLevels	      = fspan(0,10,51)
  tf_res@cnInfoLabelOn        = False
  tf_res@cnLineLabelsOn       = False
  tf_res@cnLinesOn            = False
  tf_res@cnFillDrawOrder      = "PreDraw"
  tf_res@lbOrientation        = "Vertical"
  tf_res@lbLabelFontHeightF   = 0.01
  tf_res@lbLabelFont = "Times-Roman"

  wind_velocity = gsn_csm_contour(wks,wspd_40m,tf_res)


  vec_res                       = res
  vec_res@vcMinDistanceF        = 0.025
  vec_res@vcRefLengthF          = 0.03
  vec_res@vcMinFracLengthF      = 0.2
  vec_res@vcLineArrowThicknessF = 1.0
  vec_res@vcGlyphStyle          = "CurlyVector"
  vec_res@vcRefAnnoOn           = False

  vector = gsn_csm_vector(wks,u_plane,v_plane,vec_res)


;  plres = True
;  plres@gsLineColor = "black"
;  plres@gsLineThicknessF = 0.002
;  plres@mpProjection          = "LambertEqualArea"
;  res@gsLineThicknessF = 0.002
;  poly = gsn_add_shapefile_polylines(wks,plot,"/data1/scripts/japan_prefecture_vector/japan.shp",plres)


   lat = (/36.35038603678172,35.487561/)
   lon = (/138.9458704944648,139.682594/)

   colors = (/"whitesmoke","whitesmoke"/)
   labels = (/"",""/)
   mkres = True
   mkres@gsMarkerIndex = 16
   mkres@gsMarkerSizeF = 0.02
   mkres@gsLineThicknessF = 4.0
;   do i= 0,0
;   mkres@gsMarkerColor = colors(i)
;   gsn_polymarker(wks,map,lon(i),lat(i),mkres)
;   end do


  ;---Map plot
  map_res2                      = True
  map_res2@gsnFrame             = False
  map_res2@gsnDraw              = False
  map_res2@tiMainString         = filename
;  map_res2@gsnLeftString        = tf2@description + " (" + tf2@units + ")"
;  map_res2@gsnRightString       = "Wind (" + u10@units + ")"
  map_res2@gsnStringFontHeightF = 0.015
  map_res2@pmLabelBarOrthogonalPosF = 0.125
  map_res2@lbLabelFont   = "times-roman"
  map_res2@tmYLLabelFont = "times-roman"
  map_res2@tmXBLabelFont = "times-roman"
  map_res2@lgLabelFont = "times-roman"
  map_res2@gsnStringFont = "times-roman"
  map_res2@lbLabelFontHeightF = 0.02
  map_res2@tmYLLabelFontHeightF = 0.02
  map_res2@tmXBLabelFontHeightF = 0.02
  map_res2@pmTickMarkDisplayMode  = "Always"         ; Nicer tickmark labels
  map_res2@tmYROn = False
  map_res2@tmXTOn = False
  map_res2@pmTickMarkZone = 2
;;   res@mpGridAndLimbOn        = True             ; Turn on lat/lon grid

;---Set map resources based on projection on WRF output file
  map_res2 = wrf_map_resources(f,map_res2)
  map_res2@mpFillOn                    = False
  map_res2@mpOutlineOn                 = True
  map_res2@mpDataBaseVersion           = "HighRes"
  map_res2@mpOutlineDrawOrder          = "PostDraw"
  map_res2@mpUSStateLineColor          = "Black"
  map_res2@mpPerimLineColor            = "Black"
  map_res2@mpNationalLineColor         = "Black"
  map_res2@mpLimbLineColor             = "Black"
  map_res2@mpGridLineColor             = "Black"
  map_res2@mpGeophysicalLineColor      = "Black"
  map_res2@mpUSStateLineThicknessF     = 3.0
  map_res2@mpNationalLineThicknessF    = 3.0
  map_res2@mpGeophysicalLineThicknessF = 3.0

  map_res2@mpLimitMode = "LatLon"
  map_res2@mpMinLatF     = 35.22501
  map_res2@mpMaxLatF     = 36.69029
  map_res2@mpMinLonF     = 138.7668
  map_res2@mpMaxLonF     = 140.8968

  map_res2@mpFillOn             = True
  map_res2@mpOceanFillColor     = "LightBlue"
  map_res2@mpLandFillColor      = "transparent"

  map_res2@gsnLeftString = "Wind velocity at 40m height"
  map_res2@gsnRightString = "m s~S~-1"
  map_res2@tiMainString         = ""

  map = gsn_csm_map(wks,map_res2)




  overlay(map,wind_velocity)
  overlay(map,vector)

  draw(map)

     do i= 0,1
   mkres@gsMarkerColor = colors(i)
   gsn_polymarker(wks,map,lon(i),lat(i),mkres)
   end do

  frame(wks)



  end do
end
