import earthaccess, xarray as xr, warnings
warnings.filterwarnings("ignore")
earthaccess.login(strategy="netrc")
r=earthaccess.search_data(short_name="MOD07_L2",bounding_box=(-126.46,-73.99,-114.35,-73.5),temporal=("2020-01-01","2020-01-02"),count=1)
f=earthaccess.open(r)[0]
print(type(f))
print("engines:",list(xr.backends.list_engines()))
for eng in ("h5netcdf","netcdf4","pydap","scipy"):
    try:
        ds=xr.open_dataset(f,engine=eng); print(eng,"OK",list(ds.data_vars)[:3]); break
    except Exception as e: print(eng,"FAIL",type(e).__name__,str(e)[:120])
try:
    import pyhdf; print("pyhdf yes")
except Exception as e: print("pyhdf no")
