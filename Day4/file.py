wobj = open('newFile', 'a')

print("Type lines ")
while True:
    line = input()
    if line == 'stop':
        break
    wobj.write(line + "\n")

wobj.close()

robj = open('newFile', 'r')
print(robj.read())
robj.close()
