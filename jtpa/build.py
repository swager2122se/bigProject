"""Rebuild the public-use table from pinned replication inputs."""
import hashlib
import io
from pathlib import Path
import sys
from urllib.request import urlopen
import pandas as pd

BASE = "https://raw.githubusercontent.com/friedrichgeiecke/dynamic_treatment/ac0fb953707398cbd07ce8cd4c1194f43211d0e8/data/input/"
def source(name, expected):
    if len(sys.argv) > 1:
        data = (Path(sys.argv[1]) / name).read_bytes()
    else:
        with urlopen(BASE + name, timeout=90) as response:
            data = response.read()
    if hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() != expected:
        raise ValueError(f"Unexpected input version for {name}")
    return io.BytesIO(data)

x = pd.read_csv(source("jtpa_kt.tab","11b8ebf1138d593411135cc3a1f82fcaed8b654a"),sep="\t")
base = pd.read_stata(source("expbif.dta","9d75428eb9131588bd6416fe5ef87c561792aa68"),
                     columns=["recid","ra_dt","age"], convert_categoricals=False)
base["recid"] = pd.to_numeric(base.recid).astype("int64")
merged = x.merge(base, on="recid", how="left", validate="one_to_one",indicator=True)
if not merged.pop("_merge").eq("both").all() or merged.D.value_counts().to_dict() != {1:6133,0:3090}:
    raise ValueError("Check merge and assignment counts")
dates = pd.to_datetime(merged.pop("ra_dt"),format="%y%m%d",errors="raise")
merged["year"], merged["month"] = dates.dt.year, dates.dt.month
merged["age"] = pd.to_numeric(merged.age)
if merged.isna().any().any() or not dates.dt.year.between(1987,1989).all():
    raise ValueError("Check missing fields and calendar")
out = Path(__file__).with_name("jtpa_calendar.csv")
merged.to_csv(out,index=False,lineterminator="\n")
print(merged.groupby(["year","month"]).size().unstack(fill_value=0))
print(len(merged), "matched. SHA256", hashlib.sha256(out.read_bytes()).hexdigest())
