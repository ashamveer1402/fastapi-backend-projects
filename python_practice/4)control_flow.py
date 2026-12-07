scores=[850,1050,1300]

for s in scores:
    if s>=1200:
        print(f"{s},target hit")
    elif s>=1000:
        print(f"{s},getting close")
        
    else:
        print(f"{s},far away")


for i in range(1,10,2):  #start,STOP,step
    print(f"step{i}")