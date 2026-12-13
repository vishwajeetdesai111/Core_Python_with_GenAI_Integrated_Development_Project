wobj = open('Emp.csv', 'a')

print("Type lines ")
while True:
    line = input()
    if line == 'stop':
        break
    wobj.write(line + "\n")

wobj.close()

robj = open('Emp.csv', 'r')
print(robj.read())
robj.close()
