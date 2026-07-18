def print_star(n):
    for i in range(n):
        for j in range(n - i - 2):
            print(' ', end='')
        for k in range(2 * i + 1):
            print('*', end=' ')
        print()

print_star(6)