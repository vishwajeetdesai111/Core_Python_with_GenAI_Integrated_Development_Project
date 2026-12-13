with open('newFile','r') as fobj:
  L = fobj.readlines()
  for var in L:
    print(var.strip())
