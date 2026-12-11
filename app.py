"""Tiny demo app for code-review testing."""


def greet(name):
    return f"Hello, {name}!"


def greet_shout(name):
    return greet(name).upper()


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


if __name__ == "__main__":
    print(greet_shout("world"))
    print(add(2, 3))
    print(multiply(2, 3))
