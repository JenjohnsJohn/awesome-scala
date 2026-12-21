def errors(rows):
    return [i for i, v in enumerate(rows, 1)
            if len(v) != 1 or v not in "0123456789"]


if __name__ == "__main__":
    assert errors(["3", "x", "0", ""]) == [2, 4]
    assert errors(["0"]) == []
    assert errors([]) == []
    print("All examples passed")
