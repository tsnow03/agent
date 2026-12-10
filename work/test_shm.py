import earthaccess, xarray as xr, warnings, os, tempfile
warnings.filterwarnings("ignore")
earthaccess.login(strategy="netrc")
r=earthaccess.search_data(short_name="MOD07_L2",bounding_box=(-126.46,-73.99,-114.35,-73.5),temporal=("2020-01-01","2020-01-02"),count=1)
b=earthaccess.open(r)[0].read()
with tempfile.TemporaryDirectory(dir="/dev/shm") as d:
    p=os.path.join(d,"g.hdf"); open(p,"wb").write(b)
    for eng in ("netcdf4","pydap"):
        try:
            ds=xr.open_dataset(p,engine=eng).load(); print(eng,"OK"); print(ds); break
        except Exception as e: print(eng,"FAIL",type(e).__name__,str(e)[:150])
