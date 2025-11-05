
def find_all(string: str, to_look: str, overlapping: bool = True) -> list:
    """
    Returns al list of all indexes where to_look appears in string

    :param bool overlapping: should the function look for overlapping occurances
    """
    out = []
    start = 0
    length = len(to_look)
    current = string.find(to_look, start, len(string))
    while current != -1:
        out += [current]
        if overlapping:
            start += 1
        else:
            start += length
        current = string.find(to_look, start, len(string))
        start = current
    return out


def main() -> None:
    print('find_all("hello hello hello", "hel", True)')
    print(find_all("hello hello hello", "hel", True))
    print('find_all("aaaaaa", "aa")')
    print(find_all("aaaaaa", "aa"))
    print('find_all("aaaaaa", "aa", False)')
    print(find_all("aaaaaa", "aa", False))


if __name__ == "__main__":
    main()
