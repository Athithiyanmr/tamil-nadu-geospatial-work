import xarray as xr,numpy as np,json
from cities import C
b="https://nasa-power.s3.us-west-2.amazonaws.com/"
d=xr.open_zarr(b+"merra2/temporal/power_merra2_daily_temporal_lst.zarr",consolidated=True)[["T2M","T2M_MAX","PRECTOTCORR","RH2M"]+(["T2M_MIN"] if 1 else [])]
print([v for v in xr.open_zarr(b+"merra2/temporal/power_merra2_daily_temporal_lst.zarr") if v.startswith("T2M")])
la=xr.DataArray([c[2] for c in C],dims="c");lo=xr.DataArray([c[3] for c in C],dims="c")
s=d.sel(lat=la,lon=lo,method="nearest").sel(time=slice("1981-01-01","2025-12-31")).load()
import pickle;pickle.dump(s,open("d.pkl","wb"))
print(s.isnull().sum(), s.lat.values, s.lon.values)
