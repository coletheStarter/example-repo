def list_sum(list_object, stopping_index):
    if stopping_index < 0:
        return 0
    else:
        return (list_object[stopping_index]
                + list_sum(list_object, stopping_index - 1))


random_list = [14, 7, 23, 5, 19, 8, 12, 31]

print(list_sum(random_list, 4))
