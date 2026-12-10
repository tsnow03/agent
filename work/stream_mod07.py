"""Stream MOD07_L2 granules from NASA Earthdata into xarray (no files left on disk).

HDF4 can't be read from a remote file object by any xarray engine, so each granule is
read into RAM (earthaccess -> S3/HTTPS), staged briefly in /dev/shm (RAM-backed tmpfs),
opened with the netCDF4 engine, loaded, and the temp file is deleted.
"""
import os, tempfile, warnings
import earthaccess, numpy as np, xarray as xr

warnings.filterwarnings("ignore")
BBOX = (-126.46, -73.99, -114.35, -73.5)   # Getz East (W, S, E, N)
TIME = ("2020-01-01", "2020-01-31")

def _open_one(fobj, bbox):
    with tempfile.TemporaryDirectory(dir="/dev/shm") as d:
        p = os.path.join(d, "g.hdf")
        with open(p, "wb") as out:
            out.write(fobj.read())
        ds = xr.open_dataset(p, engine="netcdf4").load()
    ds = ds.rename({k: k.split(":")[0] for k in ds.dims})
    w, s, e, n = bbox
    m = ((ds.Longitude >= w) & (ds.Longitude <= e) & (ds.Latitude >= s) & (ds.Latitude <= n))
    if not m.any():
        return None
    ds = ds.stack(pixel=("Cell_Along_Swath", "Cell_Across_Swath"))
    return ds.isel(pixel=np.flatnonzero(m.stack(pixel=("Cell_Along_Swath", "Cell_Across_Swath")).values)).reset_index("pixel", drop=True)

def stream_mod07(bbox=BBOX, time=TIME, short_name="MOD07_L2", limit=None):
    earthaccess.login(strategy="netrc")
    res = earthaccess.search_data(short_name=short_name, bounding_box=bbox, temporal=time, count=limit or 2000)
    files = earthaccess.open(res)
    parts = []
    for r, f in zip(res, files):
        ds = _open_one(f, bbox)
        if ds is not None:
            parts.append(ds.assign_coords(granule=r["umm"]["GranuleUR"]).expand_dims("granule"))
    return parts

if __name__ == "__main__":
    parts = stream_mod07(limit=3)
    print(len(parts), "granules with pixels in bbox")
    ds = xr.concat([p.drop_vars("granule").isel(granule=0) for p in parts], dim="pixel") if parts else None
    print(ds)
