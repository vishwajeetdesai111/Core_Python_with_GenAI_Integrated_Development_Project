with open('newFile', 'r') as fobj:
    for line in fobj.readlines():
        if 'king' in line:
            print(line.strip())
        else:
            print("Ghee Khatam")

