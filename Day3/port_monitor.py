login_name = input('Enter a login name:')
if(login_name == 'root' or login_name == 'admin'):
  port = input('Enter a port number:')
  if int(port) > 5000 and int(port) < 6000:
    app = "CRM"
  else:
    app = "demoApp"
  print(f'App name is:{app} running port number:{port}')
else:
  print(' sorry unable to login ')
