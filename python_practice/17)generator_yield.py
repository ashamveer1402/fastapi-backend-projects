def even_sq(limit:int):
    for n in range(limit+1):
        if n%2==0:
            yield n*n


def fake_db_session():
    print("opening db session")
    try:
        yield "db_conn_active"
    finally:
        print("closing db session")

print(list(even_sq(6)))  # have to put the yielded values in a list

for session in fake_db_session():
    print(f"using {session}")
