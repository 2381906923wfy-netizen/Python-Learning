force = {
    'frank':{'department':'tech', 'salary':3000,'level':1},
    'sarah':{'department':'marketing', 'salary':6000,'level':3},
    'roan':{'department':'marketing', 'salary':4000,'level':1},
    'jonnh':{'department':'marketing', 'salary':7000,'level':3},
    'lorde':{'department':'tech', 'salary':5000,'level':2}
}
print(force)
for worker in force:
    if force[worker]['level'] == 1:
        force[worker]['salary'] += 1000
print(force)