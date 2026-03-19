def mean(iterable = iter):
    mean = 0
    for item in iterable: mean += item
    mean /= len(iterable)
    return mean

print(f"The mean is: {str(mean([float(i) for i in input("Please input a set of numbers separated by a single space: ").split()]))}")