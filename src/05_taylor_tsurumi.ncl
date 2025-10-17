load "./taylor_diagram.ncl"
load "./taylor_metrics_table.ncl"
;**********************************
begin
; Cases [Model]
  case      = (/"GSI x JMA (D01)", "GSI x JMA (D02)", "GSI x JMA (D03)", "GSI x JMA (D04)", "GSI x NCEP(D01)", "GSI x NCEP (D02)", "GSI x NCEP (D03)", "GSI x NCEP (D04)", "GTOPO30 x JMA (D01)","GTOPO30 x JMA (D02)","GTOPO30 x JMA (D03)","GTOPO30 x JMA (D04)","GTOPO30 x NCEP (D01)","GTOPO30 x NCEP (D02)","GTOPO30 x NCEP (D03)","GTOPO30 x NCEP (D04)"/) 
  nCase     = dimsizes(case )                 ; # of Cases [Cases]

; variables compared
  var       = (/ "","" ,"","","","", "", "", "" ,"" /) 
  nVar      = dimsizes(var)                   ; # of Variables

; more info to be added [all are bogus]
  source    = (/ "", "","" , "", "" , "", "", "", "",  "" /)

; GSI x MANAL
; "Case A"      d01                   
  CA_ratio   = (/1.0712,1.0716,1.0792,1.0946,1.0988,1.0874,1.0874,1.0789,1.0739,1.0576/)
  CA_cc      = (/0.4888,0.4837,0.4797,0.4710,0.4656,0.4583,0.4522,0.4556,0.4374,0.4113/)

; "Case B"      d02
  CB_ratio  = (/1.0743,1.0727,1.0762,1.0890,1.0887,1.0717,1.0667,1.0539,1.0465,1.0260/)
  CB_cc     = (/0.4821,0.4747,0.4702,0.4613,0.4548,0.4490,0.4443,0.4526,0.4366,0.4174/)

; "Case C"      d03
  CC_ratio  = (/1.0781,1.0759,1.0797,1.0921,1.0914,1.0749,1.0714,1.0568,1.0510,1.0312/)
  CC_cc     = (/0.4834,0.4749,0.4701,0.4610,0.4535,0.4468,0.4399,0.4481,0.4319,0.4128/)

; "Case D"      d04
  CD_ratio  = (/1.0952,1.0925,1.0962,1.1100,1.1084,1.0885,1.0816,1.0622,1.0541,1.0306/)
  CD_cc     = (/0.4802,0.4720,0.4678,0.4581,0.4501,0.4434,0.4361,0.4446,0.4280,0.4101/)

; GSI x NCEP
;d01
  CE_ratio  = (/1.1236,1.1320,1.1476,1.1706,1.1841,1.1827,1.1964,1.1992,1.2013,1.1921/)
  CE_cc     = (/0.4972,0.4916,0.4865,0.4782,0.4733,0.4712,0.4660,0.4612,0.4357,0.4073/)
;d02
  CF_ratio  = (/1.0666,1.0641,1.0683,1.0808,1.0822,1.0679,1.0663,1.0553,1.0521,1.0368/)
  CF_cc     = (/0.4845,0.4769,0.4709,0.4612,0.4569,0.4556,0.4521,0.4519,0.4261,0.3995/)
;d03
  CG_ratio  = (/1.0653,1.0610,1.0635,1.0747,1.0738,1.0537,1.0476,1.0315,1.0254,1.0058/)
  CG_cc     = (/0.4750,0.4677,0.4605,0.4503,0.4469,0.4456,0.4424,0.4421,0.4185,0.3972/)
;d04
  CH_ratio  = (/1.0758,1.0705,1.0725,1.0830,1.0805,1.0571,1.0481,1.0286,1.0212,1.0003/)
  CH_cc     = (/0.4726,0.4651,0.4573,0.4465,0.4429,0.4407,0.4368,0.4350,0.4105,0.3887/)

; GTOPO x MANAL (d01, 02, 03, 04)
;d01
  CI_ratio  = (/1.1031,1.1017,1.1064,1.1180,1.1186,1.1026,1.0981,1.0846,1.0761,1.0574/)
  CI_cc     = (/0.4810,0.4747,0.4712,0.4617,0.4559,0.4472,0.4414,0.4426,0.4237,0.3949/)
;d02
  CJ_ratio  = (/1.1080,1.1029,1.1048,1.1137,1.1108,1.0885,1.0781,1.0564,1.0453,1.0226/)
  CJ_cc     = (/0.4844,0.4768,0.4704,0.4596,0.4531,0.4459,0.4405,0.4473,0.4316,0.4109/)
;d03
  CK_ratio  = (/1.1194,1.1141,1.1167,1.1264,1.1249,1.1031,1.0937,1.0711,1.0590,1.0345/)
  CK_cc     = (/0.4816,0.4739,0.4678,0.4563,0.4497,0.4403,0.4336,0.4393,0.4243,0.4060/)
;d04
  CL_ratio  = (/1.1399,1.1340,1.1354,1.1439,1.1419,1.1215,1.1142,1.0880,1.0713,1.0422/)
  CL_cc     = (/0.4829,0.4742,0.4672,0.4552,0.4484,0.4374,0.4297,0.4329,0.4179,0.4003/)
  
; GTOPO x NCEP (d01, 02, 03, 04)
;d01
  CM_ratio  = (/1.1213,1.1296,1.1431,1.1641,1.1745,1.1700,1.1799,1.1838,1.1852,1.1768/)
  CM_cc     = (/0.4908,0.4837,0.4776,0.4678,0.4620,0.4583,0.4527,0.4512,0.4251,0.3937/)
;d02
  CN_ratio  = (/1.0767,1.0734,1.0753,1.0842,1.0819,1.0641,1.0586,1.0447,1.0397,1.0236/)
  CN_cc     = (/0.4705,0.4619,0.4548,0.4436,0.4382,0.4352,0.4332,0.4389,0.4160,0.3885/)
;d03
  CO_ratio  = (/1.0817,1.0766,1.0772,1.0846,1.0802,1.0576,1.0473,1.0254,1.0171,0.9962/)
  CO_cc     = (/0.4689,0.4604,0.4526,0.4404,0.4341,0.4292,0.4253,0.4303,0.4072,0.3843/)
;d04
  CP_ratio  = (/1.0888,1.0828,1.0835,1.0904,1.0843,1.0585,1.0456,1.0206,1.0117,0.9897/)
  CP_cc     = (/0.4647,0.4559,0.4481,0.4360,0.4292,0.4241,0.4194,0.4270,0.4034,0.3811/)

; arrays to be passed to taylor_diagram. It will calculate the x xnd y coordinates.
  ratio      = new ((/nCase, nVar/),typeof(CA_cc) )  
  cc         = new ((/nCase, nVar/),typeof(CA_cc) ) 

  ratio(0,:) = CA_ratio 
  ratio(1,:) = CB_ratio
  ratio(2,:) = CC_ratio
  ratio(3,:) = CD_ratio
  ratio(4,:) = CE_ratio
  ratio(5,:) = CF_ratio
  ratio(6,:) = CG_ratio
  ratio(7,:) = CH_ratio
  ratio(8,:) = CI_ratio
  ratio(9,:) = CJ_ratio
  ratio(10,:) = CK_ratio 
  ratio(11,:) = CL_ratio
  ratio(12,:) = CM_ratio
  ratio(13,:) = CN_ratio
  ratio(14,:) = CO_ratio
  ratio(15,:) = CP_ratio
  
  cc(0,:)    = CA_cc 
  cc(1,:)    = CB_cc
  cc(2,:)    = CC_cc
  cc(3,:)    = CD_cc
  cc(4,:)    = CE_cc
  cc(5,:)    = CF_cc
  cc(6,:)    = CG_cc
  cc(7,:)    = CH_cc
  cc(8,:)    = CI_cc
  cc(9,:)    = CJ_cc
  cc(10,:)    = CK_cc
  cc(11,:)    = CL_cc
  cc(12,:)    = CM_cc
  cc(13,:)    = CN_cc
  cc(14,:)    = CO_cc
  cc(15,:)    = CP_cc
;**********************************
; create plot
;**********************************
  varSource = var +"_"+ source              ; add extra info [*not* required]

  ty_opt   = True                           ; taylor diagram with options
        
  ty_opt@Markers       = (/4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4/)
  ty_opt@gsMarkerThicknessF = 2.0
    ty_opt@Colors        = (/"darkorchid1","darkseagreen1","deeppink1","deepskyblue1","darkorchid4","darkseagreen4","deeppink4","deepskyblue4","azure2","green1","yellow1","darkorange1","azure4","green4","yellow4","darkorange4"/)
  ty_opt@caseLabels    = case

  ty_opt@varLabelsYloc =  0.45               ; Move location of variable labels [default 0.45]
  ty_opt@caseLabelsFontHeightF = 0.14       ; make slight larger   [default=0.12 ]
  ty_opt@varLabelsFontHeightF  = 0.011      ; make slight smaller  [default=0.013]
 
  ty_opt@tiMainString  = ""           ; title
  ty_opt@stnRad        = (/ 0.5, 1.5 /)     ; additional standard radii
  ty_opt@ccRays        = (/ 0.6, 0.9 /)     ; correllation rays
  ty_opt@centerDiffRMS = True               ; RMS 'circles'
  ty_opt@gsMarkerSizeF = 0.010
  ty_opt@gsMarkerThicknessF = 1.0

  wks   = gsn_open_wks("eps","taylor.tsurumi")      ; send graphics to PNG file
  setvalues wks
  "wkFont" : "Times-Roman"
end setvalues
  plot  = taylor_diagram(wks,ratio,cc,ty_opt)

;**************************************************
; fill an array for a "taylor metrics table"
;**************************************************

  season    = (/ "ANN" /)
  nSeason   = dimsizes(season)

  table     = new ( (/nCase,nSeason,nVar/), typeof(ratio) )
  table(0,0,:) = CA_ratio
  table(1,0,:) = CB_ratio
  table(2,0,:) = CC_ratio
  table(3,0,:) = CD_ratio
  table(4,0,:) = CE_ratio
  table(5,0,:) = CF_ratio
  table(6,0,:) = CG_ratio
  table(7,0,:) = CH_ratio
  table(8,0,:) = CI_ratio
  table(9,0,:) = CJ_ratio
  table(10,0,:) = CK_ratio
  table(11,0,:) = CL_ratio
  table(12,0,:) = CM_ratio
  table(13,0,:) = CN_ratio
  table(14,0,:) = CO_ratio
  table(15,0,:) = CP_ratio
  
  tt_opt        = True
  tt_opt@pltType= "eps"                  ; "eps" [default], "pdf", "ps"
                                         ; "png", "gif" [if you have ImageMajik 'convert']
  tt_opt@color0 = "palegreen2"
  tt_opt@color1 = "tomato2"


  taylor_metrics_table("taylor.000002", varSource, case ,season, table, tt_opt)
end 
