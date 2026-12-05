import re
from copy import deepcopy


def click_button(button: str, curr: int) -> int:
    if re.match(r"^\d+$", button):
        if curr == 0:
            return int(button)
        return int(str(curr) + button)
    if re.match(r"^\*\d$", button):
        return int(button.removeprefix("*")) * curr
    if re.match(r"^\/\d$", button):
        if curr == 0:
            return 0
        return curr // int(button.removeprefix("/"))
    if re.match(r"^\d->\d$", button):
        left, right = button.split("->")
        return int(str(curr).replace(left, right))
    if button == "oct":
        return int(oct(curr).removeprefix("0o"))
    if button == "bksp":
        return curr // 10
    raise Exception("Not possible")


def click_buttons(lines: list[str], part2=False) -> None:
    buttons = lines[0].replace("[", "").replace("]", "").split(" ")
    seen = set([0])
    previous = deepcopy(seen)
    i = 0

    while previous:
        current = set()
        for start in previous:
            for button in buttons:
                res = click_button(button, start)
                if res in seen or res > 9999:
                    continue
                seen.add(res)
                current.add(res)

        previous = current
        i += 1
        if not part2 and i == 3:
            break

    print(f"Part {2 if part2 else 1}: {sum(seen)}")


def main(lines: list[str]) -> None:
    click_buttons(lines)
    click_buttons(lines, part2=True)
