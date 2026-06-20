import rpyc
print("connection to RCP server on port 18812")
conn= rpyc.connect('localhost',18812)
remote= conn.root
print("connection established")

result_add= remote.exposed_add_numbers(5,6)
print(f'the result of addition {result_add}')
result_sub= remote.exposed_sub_numbers(5,6)
print(f'the result of sub {result_sub}')
result_multi= remote.exposed_multi_numbers(5,6)
print(f'the result of multiplicatipon {result_multi}')
result_divide= remote.exposed_divide_numbers(5,6)
print(f'the result of division {result_divide}')
result_great= remote.exposed_great("mosafa mohamed")
print(f'the result of greation {result_great}')


