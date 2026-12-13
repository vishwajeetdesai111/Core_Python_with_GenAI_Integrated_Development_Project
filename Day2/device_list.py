devices = []
print(f'No.of devices:{len(devices)}')

c = 0
while(c < 5):
  dname = input('Enter a device name:')
  devices.append(dname) 
  c = c + 1
print(f'\nNo.of devices:{len(devices)}')
print('List of devices:-')
for var in devices:
  print(var)
