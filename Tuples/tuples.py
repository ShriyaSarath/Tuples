tuplex = ("tuple",False,3.2,1)
print(tuplex)

tuplex = (4,6,2,8,3,1)
print(tuplex)
tuplex = tuplex + (1,)
print(tuplex)

tuplex = (10,20,30,40,80,90,90,60,50,50,50,90)
print(tuplex.count(50))
print(tuplex.count(90))

tuplex = (2,3,4,5,7,9,6,7,3,4)
print("Orginal tuple: ",tuplex)

_slice = tuplex[3:5]
print(_slice)

_slice = tuplex[:6]
print(_slice)