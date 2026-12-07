stats={"math":90,"cs": 95}
stats["physics"]=88
for subject , score in stats.items():
    print(f"{subject}: {score}")

del stats["physics"]
print(stats.get("cs"))
print(stats.get("bio",0))


for subject , score in stats.items():
    print(f"{subject}: {score}")