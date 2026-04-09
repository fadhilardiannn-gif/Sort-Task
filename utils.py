def input_int(msg):
    val = input(msg)
    try:
        return int(val)
    except:
        return 0


def line():
    print("-" * 40)