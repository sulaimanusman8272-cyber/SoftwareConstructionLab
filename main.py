def greet(name):
    print(f"Hello, {name}!")


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


if __name__ == "__main__":
    greet("Student")
    print("2 + 3 =", add(2, 3))
    print("4 * 5 =", multiply(4, 5))