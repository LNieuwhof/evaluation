
li = [1,2,3,4,5,6,7,8,9,10]


def addnumber(num):
       out = []
       for i in li:
              o = i + num
              out.append(o)
       return out

result = addnumber(10)

print(result)

out = [n + 10 for n in li]

print(out)