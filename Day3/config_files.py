config_Files = ('/etc/f1', '/etc/f2', '/etc/f3', '/etc/f4')
configs = list(config_Files)

del configs[1]
configs.append('C:\\win32\\f1.cfg')
configs[0] = '/etc/hosts'

print(configs)

