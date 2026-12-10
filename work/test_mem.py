import earthaccess, xarray as xr, netCDF4, warnings
warnings.filterwarnings("ignore")
earthaccess.login(strategy="netrc")
r=earthaccess.search_data(short_name="MOD07_L2",bounding_box=(-126.46,-73.99,-114.35,-73.5),temporal=("2020-01-01","2020-01-02"),count=1)
f=earthaccess.open(r)[0]
b=f.read(); print(len(b)/1e6,"MB")
try:
    nc=netCDF4.Dataset("mem.hdf",memory=b)
    ds=xr.open_dataset(xr.backends.NetCDF4DataStore(nc))
    print(ds); 
except Exception as e: print("netcdf4 mem FAIL",type(e).__name__,e)
try:
    from osgeo import gdal; print("gdal yes", gdal.VersionInfo(), gdal.GetDriverByName("HDF4"))
except Exception as e: print("gdal no",e)
