def summary(label,*nums,scale=1,**meta):
    total=sum(nums)*scale
    return f"{label}:{total} | meta={meta}"



print(summary("asham",10,20,30,scale=2,mode="practice"))