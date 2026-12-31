"""From repo root run python calendar-check/audit.py [path/to/expbif.dta]."""
import hashlib
import io
import sys
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import pandas as pd
from scipy.stats import chi2

HERE = Path(__file__).resolve().parent
URL = ("https://raw.githubusercontent.com/friedrichgeiecke/dynamic_treatment/"
       "ac0fb953707398cbd07ce8cd4c1194f43211d0e8/data/input/expbif.dta")
FEATURES = ["age", "edu", "prevearn"]


def load(path=None):
    if path:
        raw = Path(path).read_bytes()
    else:
        with urlopen(URL, timeout=90) as response:
            raw = response.read()
    digest = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    if digest != "9d75428eb9131588bd6416fe5ef87c561792aa68":
        raise ValueError("Wrong Stata source version")
    base = pd.read_stata(io.BytesIO(raw), columns=["recid", "site", "ra_stat", "ra_dt"],
                         convert_categoricals=False)
    base.recid = base.recid.astype(int)
    d = pd.read_csv(HERE.parent / "jtpa/jtpa_calendar.csv")
    d = d.merge(base, how="left", on="recid", validate="one_to_one")
    assert len(d) == 9223 and not d.isna().any().any()
    assert d.site.str.strip().ne("").all() and d.site.nunique() == 16
    assert (d.D == d.ra_stat.astype(int).map({1: 1, 2: 0})).all()
    dates = pd.to_datetime(d.ra_dt, format="%y%m%d")
    assert dates.dt.year.equals(d.year.astype(dates.dt.year.dtype))
    assert (dates.dt.month == d.month).all()
    # Derive the split once per ID before touching outcomes or constructing streams.
    d["split"] = d.recid.map(split_for)
    return d.drop(columns=["ra_stat", "ra_dt"]).sort_values("recid").reset_index(drop=True)


def split_for(recid):
    bucket = int(hashlib.sha256(f"jtpa-v1/{recid}".encode()).hexdigest(), 16) % 10
    return "train" if bucket < 6 else "validation" if bucket < 8 else "test"


def stream_indices(year, seed):
    """Positions in one annual pool. Use one fixed month vector for all orders."""
    if year.year.nunique() != 1 or year.split.nunique() != 1 or not year.recid.is_unique:
        raise ValueError("Pass one year, one split, one row per ID")
    rng = np.random.default_rng(seed)
    order = np.lexsort((rng.random(len(year)), year.month.to_numpy()))
    site = year.site.to_numpy()[order]
    within = order.copy()
    for label in np.unique(site):
        mask = site == label
        within[mask] = rng.permutation(order[mask])
    assert np.array_equal(year.site.to_numpy()[within], site)
    orders = dict(original=order, pooled=rng.permutation(order), within_site=within)
    for idx in orders.values():
        assert np.array_equal(np.sort(idx), np.arange(len(year)))
    return year.month.to_numpy()[order], orders


def composition(year, draws=1999):
    # Fixed slots. Reassign whole records across all slots or only within site.
    month = year.month.to_numpy() - 1
    counts = np.bincount(month)
    assert len(counts) == 12 and counts.min() > 0
    x = year[FEATURES].to_numpy(float)
    x -= x.mean(axis=0)
    total = (x*x).sum(axis=0)
    def statistic(idx):
        sums = np.array([np.bincount(month, weights=col[idx]) for col in x.T])
        return (sums**2 / counts).sum(axis=1) / total
    domains = [np.flatnonzero(year.site.to_numpy() == site) for site in sorted(year.site.unique())]
    ids = np.arange(len(year))
    obs = statistic(ids)
    rows = []
    for mode in ["pooled", "within_site"]:
        rng = np.random.default_rng(481)
        null = []
        for _ in range(draws):
            if mode == "pooled":
                idx = rng.permutation(ids)
            else:
                idx = ids.copy()
                for domain in domains:
                    idx[domain] = rng.permutation(domain)
            null.append(statistic(idx))
        null = np.asarray(null)
        # Joint statistic weights each standardized feature equally.
        for j, feature in enumerate(FEATURES + ["mean_of_three"]):
            actual = obs[j] if j < 3 else obs.mean()
            ref = null[:, j] if j < 3 else null.mean(axis=1)
            rows.append([feature, mode, 100*actual, 100*np.median(ref),
                         100*np.quantile(ref,.95), (1 + (ref >= actual).sum())/(draws+1)])
    return pd.DataFrame(rows, columns=["variable","shuffle","observed_pct","median_pct",
                                       "p95_pct","upper_tail"])


def month_test(train, adjust):
    """Joint HC2 Wald test of 11 month-by-offer coefficients in training data."""
    months = pd.get_dummies(train.month, drop_first=True, dtype=float).to_numpy()
    base = np.ones((len(train), 1))
    if adjust:
        sites = pd.get_dummies(train.site, drop_first=True, dtype=float).to_numpy()
        z = train[FEATURES].to_numpy()
        base = np.column_stack((base, sites, (z-z.mean(0))/z.std(0)))
    controls = np.column_stack((base, months))
    X = np.column_stack((controls, controls * train.D.to_numpy()[:,None]))
    assert np.linalg.matrix_rank(X) == X.shape[1]
    y = train.earnings.to_numpy()
    inverse = np.linalg.pinv(X)
    beta = inverse @ y
    leverage = (X * inverse.T).sum(axis=1)
    assert leverage.max() < 1 - 1e-8
    scores = inverse * ((y - X @ beta)/np.sqrt(1-leverage))
    v = scores @ scores.T
    k = months.shape[1]
    b = beta[-k:]
    w = b @ np.linalg.solve(v[-k:, -k:], b)
    return w, chi2.sf(w,k)


def main(path=None):
    d = load(path)
    year = d[d.year == 1988]
    counts = pd.crosstab(year.site, year.month)
    counts.to_csv(HERE/"site_counts.csv")
    print(pd.crosstab(d.year, d.split))
    print("Sites present all year", counts.index[counts.min(axis=1)>0].tolist())
    print("Sites per month", (counts>0).sum().tolist())
    stable = year[year.site.isin(counts.index[counts.min(axis=1)>0])]
    print("Full-coverage rows",len(stable))
    comp = pd.concat([composition(frame).assign(sample=name)
                      for frame,name in [(year,"all"),(stable,"all_months")]],ignore_index=True)
    comp.to_csv(HERE/"composition.csv",index=False,float_format="%.5f")
    print(comp.round(5).to_string(index=False))
    train = year[year.split == "train"]
    group = train.groupby("D").earnings.agg(["mean","var","size"])
    diff = group.loc[1,"mean"]-group.loc[0,"mean"]
    se = np.sqrt((group["var"]/group["size"]).sum())
    report = [f"1988 training IDs = {len(train)}", f"Offers = {train.D.sum()}",
              f"Controls = {len(train)-train.D.sum()}", f"Mean difference = {diff:.2f}",
              f"SE = {se:.2f}", f"95% normal interval = [{diff-1.96*se:.2f}, {diff+1.96*se:.2f}]"]
    for adjust in (False, True):
        w,p = month_test(train,adjust)
        report.append(f"Month interactions, adjusted={adjust}, Wald chi2(11) = {w:.3f}, p = {p:.4f}")
    print("\n".join(report))
    (HERE/"earnings.txt").write_text("\n".join(report)+"\n")
    for seed in range(100):
        stream_indices(train, seed)
    print("100 paired training streams checked")


if __name__ == "__main__":
    main(*sys.argv[1:])
