TupleVer1=tuple('SWAAAG')
ListVer1=['S','W','A','A','A','G']

print(f"Tuplever1: id={id(TupleVer1)} type={type(TupleVer1)}")
print(f"List: id={id(ListVer1)} type={type(ListVer1)}")

TupleVer2=tuple('SWAAOG')
ListVer1[0]='G'

print(f"TupleVer2: id={id(TupleVer2)} type={type(TupleVer2)}")
print(f"List: id={id(ListVer1)} type={type(ListVer1)}")
