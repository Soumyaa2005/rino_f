def add(a:int,b:int = 5):
    print(a + b)
add(2,3)

def m_add(*a: int):
    return sum(a)
if __name__ == '__main__':     
    add(4,5)
    a = add(6,7)
    print(a)
    print(m_add(8,10,38,26,98))