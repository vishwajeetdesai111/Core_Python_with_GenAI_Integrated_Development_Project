class Enrollment:
  def __init__(self,en,edb,ebg):
    self.emp_name = en
    self.emp_DOB = edb
    self.emp_Bgroup = ebg
    print('Enrollment is done')
  def display(self):
    print('-' * 35)
    print(f'Emp name is: {self.emp_name}')
    print('-' * 35)
    print(f'DOB:{self.emp_DOB} BloodGroup: {self.emp_Bgroup}')
    print('-' * 35)

obj1 = Enrollment('Arun','1st Jan','A+')
obj1.display()
