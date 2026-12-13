records = ('101,raj,sales,pune,1000','102,tom,HR,bglore,2000',
           '103,leo,prod,mumbai,3000','104,shan,sales,hyd,4000',
           '105,bibu,prod,chennai,5000')

total_cost = 0
for record in records:
    emp_id, name, dept, city, cost = record.split(',')
    print(f'Emp name: {name.title()}  |  City: {city.upper()}')
    total_cost += int(cost)

print(f'\nTotal cost: {total_cost}')
