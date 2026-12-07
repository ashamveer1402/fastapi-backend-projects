def divide( a: int , b: int)->int:
    if(b==0):
        raise ValueError("cant divide by 0")
    return (a//b)


try:
     print(divide(10,5))
     print(divide (10,0))
     
except ValueError as e:
    print(f"caught error: {e}")
finally:
    print("division attempt finished ")
