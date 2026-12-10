import earthaccess, xarray as xr, warnings
from osgeo import gdal
warnings.filterwarnings("ignore")
gdal.UseExceptions()
earthaccess.login(strategy="netrc")
r=earthaccess.search_data(short_name="MOD07_L2",bounding_box=(-126.46,-73.99,-114.35,-73.5),temporal=("2020-01-01","2020-01-02"),count=1)
b=earthaccess.open(r)[0].read()
gdal.FileFromMemBuffer("/vsimem/g.hdf",b)
d=gdal.Open("/vsimem/g.hdf")
subs=d.GetSubdatasets(); print(len(subs))
for s in subs[:40]: print(s[1])
