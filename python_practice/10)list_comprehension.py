#[expression for item in iterable if condition]

nums=[-3,-1,0,2,4,5]
even_sq=[n*n for n in nums if n%2==0 and n>0]
pos=[f"val={n}" for n in nums if n>0]

print(even_sq)
print(pos)