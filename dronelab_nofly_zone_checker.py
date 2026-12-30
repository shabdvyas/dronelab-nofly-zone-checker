"""Check distance to simulated no-fly zones (demo data only)."""
import math
R=6371008.8
# Simulated zones: name, lat, lon, radius_m
ZONES=[("Regional Airport (simulated)",23.6500,73.8000,5000),
       ("Military Area (simulated)",23.5000,73.6000,3000),
       ("Power Plant (simulated)",23.7200,73.6500,2000),
       ("City Centre Restriction (simulated)",23.5859,73.7125,500)]

def distance_m(a,b):
    lat1,lon1=map(math.radians,a); lat2,lon2=map(math.radians,b)
    h=math.sin((lat2-lat1)/2)**2+math.cos(lat1)*math.cos(lat2)*math.sin((lon2-lon1)/2)**2
    return 2*R*math.asin(math.sqrt(h))

def bearing(a,b):
    lat1,lon1=map(math.radians,a); lat2,lon2=map(math.radians,b)
    x=math.sin(lon2-lon1)*math.cos(lat2)
    y=math.cos(lat1)*math.sin(lat2)-math.sin(lat1)*math.cos(lat2)*math.cos(lon2-lon1)
    return (math.degrees(math.atan2(x,y))+360)%360

def check(point, buffer_m=500):
    rows=[]
    for name,lat,lon,radius in ZONES:
        d=distance_m(point,(lat,lon)); clearance=d-radius
        verdict="INSIDE - DO NOT FLY" if clearance<0 else "CAUTION (buffer)" if clearance<buffer_m else "CLEAR"
        rows.append((name,d,radius,clearance,bearing(point,(lat,lon)),verdict))
    return sorted(rows,key=lambda r:r[3])

def main():
    print("DroneLab No-Fly Zone Distance Checker (SIMULATED DATA)"); print("="*74)
    for label,point in [("Open field site",(23.5600,73.7600)),
                        ("Near town site",(23.5900,73.7180)),
                        ("Airport-side site",(23.6400,73.7800))]:
        print(f"\n{label}: {point[0]:.4f}, {point[1]:.4f}")
        for name,d,radius,clear,brg,verdict in check(point):
            print(f"  {name:<38} centre {d:>6.0f} m | radius {radius:>4} m | "
                  f"clearance {clear:>+6.0f} m | bearing {brg:3.0f}° | {verdict}")
    print("\nNote: simulated zones for education - always check official airspace maps before flying.")

if __name__ == "__main__":
    main()
