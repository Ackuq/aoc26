def click_button(button: str, curr: int) -> int:
    if button.isdigit():
        if curr == 0:
            return int(button)
        return int(str(curr) + button)
    if button[0] == "*":
        return int(button.removeprefix("*")) * curr
    if button[0] == "/":
        return curr // int(button.removeprefix("/"))
    if button[1:3] == "->":
        left, right = button.split("->")
        return int(str(curr).replace(left, right))
    if button == "oct":
        return int(oct(curr).removeprefix("0o"))
    if button == "bksp":
        return curr // 10
    raise Exception("Not possible")


def click_buttons(lines: list[str], part2=False) -> None:
    buttons = [line[1:-1] for line in lines[0].split(" ")]
    seen = set([0])
    next = seen.copy()
    i = 0

    while next:
        current = next
        next = set()
        for start in current:
            for button in buttons:
                res = click_button(button, start)
                if res in seen or res > 9999:
                    continue
                seen.add(res)
                next.add(res)

        i += 1
        if not part2 and i == 3:
            break

    print(f"Part {2 if part2 else 1}: {sum(seen)}")


def main(lines: list[str]) -> None:
    click_buttons(lines)
    click_buttons(lines, part2=True)
