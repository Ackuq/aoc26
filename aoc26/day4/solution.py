def valid_substring(s: str, length: int):
    chunks = [s[i : i + length] for i in range(0, len(s), length)]
    chunks[-1] += "?" * (len(chunks[0]) - len(chunks[-1]))
    for chunk in zip(*chunks):
        characters = set(chunk)
        characters.discard("?")
        if len(characters) > 1:
            return False
    return True


def part1(lines: list[str], part2: bool = False) -> None:
    instructions = 0
    for line in lines:
        letters = set(line)
        letters.discard("?")
        min_length = len(letters)
        if not min_length:
            instructions += 1
            continue
        for i in range(min_length, len(line) + 1):
            if valid_substring(line, i):
                instructions += i
                break
    print(f"Part {'2' if part2 else '1'}: {instructions}")


def part2(lines: list[str]) -> None:
    part1(["".join(lines)], part2=True)


def main(lines: list[str]) -> None:
    part1(lines)
    part2(lines)
