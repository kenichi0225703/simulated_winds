;----------------------------------------------------------------------
; Concepts illustrated:
;   - Writing a CSV file with a header using write_table
;   - Appending data of mixed types to a CSV file inside a loop
;   - Writing select WRF-ARW data to a CSV file
;----------------------------------------------------------------------
; This example writes a subset of the data based on an array of
; lat / lon values.
;----------------------------------------------------------------------
; These files are loaded by default in NCL V6.4.0 and newer
; load "$NCARG_ROOT/lib/ncarg/nclscripts/csm/gsn_code.ncl"
; load "$NCARG_ROOT/lib/ncarg/nclscripts/csm/gsn_csm.ncl"
; load "$NCARG_ROOT/lib/ncarg/nclscripts/wrf/WRFUserARW.ncl"

begin
  ;Set variables  
  input_dir   = "./wrfout/wrfout_d04*"
  output_dir  = "./"
  csv_filename = "wrfout_d04_wind.csv"
  lats = (/35.48/)
  lons = (/139.68/)
  height = (/200./)

  ;Get list of files
  files = systemfunc ("ls -1 " + input_dir)

  ;---Calculate i,j locations of data closest to set of lat/lon point
  nlatlon = dimsizes(lats)
  loc = wrf_user_ll_to_xy(addfile(files(0), "r"), lons, lats, True)   ; 2 x nlatnlon

  ;---Set up CSV file and header information for the file
  system("rm -f " + csv_filename)                ; Remove file in case it exists.
  fields = (/"TIME_UTC", "LAT", "LON", "Wind_u", "Wind_v"/)

  ;---Create a header line for CSV file
  dq     = str_get_dq()
  fields = dq + fields + dq                      ; Pre/append quotes to field names
  header = [/str_join(fields,",")/]              ; Header is field names separated by commas.

  ; Format to use for writing each variable to CSV file.
  format = "%s,%6.2f,%7.2f,%6.2f,%6.2f"

  ; Write header to CSV file
  write_table(output_dir + csv_filename, "w", header, "%s")   

  ; Loop through each file
  do f = 0, dimsizes(files) - 1
    file_path = files(f) 
    print("Processing file: " + file_path)
    a = addfile(file_path, "r")
    times = wrf_user_list_times(a)         ; "2008-09-29_18:30:00", etc
    
    u  = wrf_user_getvar(a,"ua",-1)        ; u averaged to mass points
    v  = wrf_user_getvar(a,"va",-1)        ; v averaged to mass points
    ;p  = wrf_user_getvar(a, "pressure",-1) ; pressure is our vertical coordinate
    z  = wrf_user_getvar(a, "z",-1)        ; grid point height
    
    u_plane  = wrf_user_intrp3d( u,z,"h",height(0),0.,False)
    v_plane  = wrf_user_intrp3d( v,z,"h",height(0),0.,False)
    
    ;tk2 = wrf_user_getvar(a, variable, -1)
    ntimes = dimsizes(times)
    print("ntimes = " + ntimes)
	
    print(loc)
    ; Loop through each time step and desired list of lat/lon values,
    ; and write a single line of data to CSV file.
    do it = 0, ntimes - 1
      nln   = loc(0)
      nlt   = loc(1)
      aaa = a->XLONG(0,0,:)
      print(min(aaa))
      print(max(aaa))
      
      lat1  = a->XLAT(0,nlt,nln)    ; nearest grid point
      lon1  = a->XLONG(0,nlt,nln)
      alist = [/times(it), lat1, lon1, u_plane(nlt,nln), v_plane(nlt,nln)/]   ; Store data to be written in a list.
      write_table(output_dir + csv_filename, "a", alist, format)     ; Write list to CSV file.
    end do
  end do
end
