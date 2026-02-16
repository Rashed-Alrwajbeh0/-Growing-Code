def ft_count_harvest_recursive(x=-1, i=1, z=1):
    if (x == -1):
        x = int(input("Days until harvest: "))
    if (x != 0):
        print("Day ", z)
        ft_count_harvest_recursive(x - 1, 0, z + 1)
    if (i):
        print("Harvest time!")
