name = "Dave"
# greeting("John")
count = 1


def another():
    color = "blue"
    global count
    count += 1
    print("")
    print(count)

    def greeting(name):
        nonlocal color
        color = "red"
        print("")
        print(color)
        print(name)

    greeting("Dave")


another()
