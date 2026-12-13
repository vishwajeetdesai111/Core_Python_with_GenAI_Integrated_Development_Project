devices = [{'id': 'R1', 'name': 'routerA', 'config': '/etc/f1'},
           {'id': 'R2', 'name': 'routerB', 'config': '/etc/f2'},
           {'id': 'R3', 'name': 'routerC', 'config': '/etc/f3'}]

print(type(devices))
print(f'    type of each device: {type(devices[0]).__name__}')

print('\nQ2. contents of /etc/f2:')
with open('/etc/f2', 'r') as f:
    print(f.read())

for device in devices:
    if device['config'] == '/etc/f3':
        device['config'] = '/etc/lib/f3.cfg'
print('\nQ3. updated devices:')
for device in devices:
    print(f"    {device['id']} {device['name']} -> {device['config']}")


for device in devices:
    device['device_status'] = False
print('\nQ4. devices with device_status:')
for device in devices:
    print(f'    {device}')

