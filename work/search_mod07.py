import earthaccess
earthaccess.login(strategy="netrc")
bbox=(-126.46,-73.99,-114.35,-73.5)
for sn in ("MOD07_L2","MYD07_L2"):
    r=earthaccess.search_data(short_name=sn,bounding_box=bbox,temporal=("2020-01-01","2020-01-31"),count=2000)
    print(sn,len(r))
    if r and sn=="MOD07_L2":
        print(r[0]["meta"]["concept-id"], r[0]["umm"].get("CollectionReference"))
        print(r[0].data_links(), r[0].data_links(access="direct"))
