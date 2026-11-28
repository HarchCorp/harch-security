import json, os

os.chdir('/home/z/my-project/research')
files = ["01_competitor_benchmark", "02_audience_journeys", "03_sitemap",
         "04_design_system", "05_localization", "06_seo_keywords"]
for name in files:
    d = json.load(open(f"{name}.json"))
    meta = d.get("meta", {})
    print(f"== {name}")
    print(f"   top-keys: {list(d.keys())}")
    for k in ("entry_count", "deep_count", "standard_count", "inspiration_count",
              "en_page_count", "fr_page_count", "method"):
        if k in meta:
            val = str(meta[k])[:120]
            print(f"   meta.{k} = {val}")
    for k, v in d.items():
        if isinstance(v, list):
            print(f"   {k}: list[{len(v)}]")
        elif isinstance(v, dict) and k not in ("meta",):
            print(f"   {k}: dict{list(v.keys())[:12]}")
    print()
