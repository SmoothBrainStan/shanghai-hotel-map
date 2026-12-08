# Shanghai hotel map

Phone-friendly map of Thompson Shanghai Expo and nearby Hyatt-family hotels.
Edit `src.html`, then `py -3 build.py` to make the single-file `index.html` (Leaflet 1.9.4 inlined from `vendor/`).

## Coordinates (WGS-84, checked 2026-12-07)

| Hotel | lat, lng | Source |
|---|---|---|
| Thompson Shanghai Expo (1399 Shibo Ave) | 31.187831, 121.485941 | Not named in OSM. Trip.com point (GCJ-02) converted to WGS-84; lands inside OSM way 441881199 "世博天地" (Expo Terra complex). Tower not drawn in OSM. |
| UrCove Lujiazui Expo | 31.206095, 121.508985 | OSM nodes 11828515702/11828516392, 2266 Pudong South Rd |
| Andaz Xintiandi | 31.224080, 121.470960 | OSM way 372180392, 88 Songshan Rd |
| UrCove on the Bund | 31.233363, 121.488747 | OSM way 446933520 "Bund 15", 15 Zhongshan East 2nd Rd (address match; converted Trip.com point lands on it) |
| Andaz Shanghai ITC | 31.194873, 121.428321 | Converted Trip.com point; inside OSM way 390368633 "徐家汇中心" (ITC). Tower not drawn. |
| Park Hyatt Shanghai | 31.236314, 121.502944 | OSM node 14158794007, on Shanghai World Financial Center footprint |
| Grand Hyatt Shanghai | 31.237265, 121.501393 | OSM node 14158794008 / Jin Mao Tower way 376075961 |
| Hyatt on the Bund | 31.247280, 121.488610 | OSM way 189037696 上海外滩茂悦大酒店, 199 Huangpu Rd |
| Hyatt Centric Zhongshan Park | 31.220200, 121.416795 | Converted Trip.com point next to unnamed buildings on Dingxi Rd (1555 Dingxi Rd). ~50 m uncertainty. |
| Hyatt Place Tianshan Plaza | 31.210670, 121.403820 | OSM node 7123565119, inside SOHO Tianshan Plaza |
| Hyatt Regency Global Harbor | 31.233875, 121.407841 | Converted Trip.com point; on the Global Harbor tower footprints (718 Ningxia Rd) |

Trip.com "gg" coordinates are GCJ-02. Check: Grand Hyatt's converted Trip.com point lands 25 m from its OSM pin.
