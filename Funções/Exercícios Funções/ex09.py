def lancar_dado():
    from random import randint
    return randint(1,6)
num_do_dado = lancar_dado()
print(f'O número que caiu no dado é o {num_do_dado}.')
