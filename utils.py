def simple_train_test_split(array, train_size=0.8):
    """
    Splits the array into training and testing sets.
    returns (train_set, test_set)
    """
    n = len(array)
    return array[:int(n * train_size)], array[int(n * train_size):]