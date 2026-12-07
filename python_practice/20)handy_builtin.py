names=["asham","moulik","saihaj"]
scores=[92,100,114]

for idx, (name,score) in enumerate(zip(names,scores),start=1):
    print(f"{idx}. {name}->{score}")


ranked=sorted(zip(names,scores), key=lambda pair: pair[1], reverse=True)
print("top pair", ranked[0])
print("total score ", sum(scores), "| max:", max(scores),"| min:", min(scores))
print("is int", isinstance(scores[0],int))