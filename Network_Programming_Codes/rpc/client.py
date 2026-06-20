import rpyc


print("connecting on port 18814")
client=rpyc.connect('localhost',18814)
run=client.root


print(run.exposed_add(3,4))
print(run.exposed_sub(3,4))
print(run.exposed_multi(3,4))
print(run.exposed_div(3,4))
print(run.exposed_name("mostafffffffaaaa"))