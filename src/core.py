import csv
def run(root):
 sensors=[('soil-1',32,33),('soil-2',35,47),('temp-1',28.4,28.7),('temp-2',29.1,30.8)];rows=[]
 for sid,a,b in sensors:gap=abs(a-b);rows.append({'sensor':sid,'primary':a,'reference':b,'absolute_gap':round(gap,2),'status':'CALIBRATE' if gap>1.5 else 'HEALTHY'})
 p=root/'artifacts/sensor_health.csv';p.parent.mkdir(exist_ok=True)
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 return p
