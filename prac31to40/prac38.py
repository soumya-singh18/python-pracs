# num=5
# for i in range(num,0,-1):
#     print("  "*(num-i)+"*  "*i)

# n = 5
# for i in range(1, n + 1):
#     print(" " * (n - i) + "*" * (2 * i - 1))
# n = 5
# # Top Half
# for i in range(1, n + 1):
#     print("" * i + " " * (2 * (n - i)) + "" * i)
# # Bottom Half
# for i in range(n, 0, -1):
#     print("" * i + " " * (2 * (n - i)) + "" * i)
# n = 5
# for i in range(1, n + 1):
#     print("* " * i)


rows = 5
cols = 5

for r in range(1, rows + 1):
    if r in (1, rows):
        print('* ' * cols)
    else:
        print('*' + ' ' * (2 * cols - 3) + '*')
