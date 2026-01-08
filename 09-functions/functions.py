def hello():
    print("")
    print("Hello World!")


# hello()


def hello_world():
    print("")
    print("HELLO WORLD!")


# hello_world()


def sum(num1=0, num2=0):
    if type(num1) is not int or type(num2) is not int:
        return
    return num1 + num2


# total = sum(1, 3)
# print(total)


def multiple_items(*args):
    print("")
    print(args)
    print("")
    print(type(args))


# multiple_items("Dave", "John", "Sara")


def mult_named_items(**kwargs):
    print("")
    print(kwargs)
    print("")
    print(type(kwargs))


mult_named_items(first="Dave", last="Gray")
