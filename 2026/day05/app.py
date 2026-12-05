import os


def button_press(display, button):
    match button:
        case ("append", digit):
            result = digit if display == "0" else display + digit
        case ("mul", n):
            result = str(int(display) * n)
        case ("div", n):
            result = str(int(display) // n)
        case ("replace", old, new):
            result = display.replace(old, new)
        case ("oct",):
            result = format(int(display), "o")
        case ("bksp",):
            result = display[:-1] or "0"
    # the screen shows at most 4 digits; a press that would exceed that does nothing
    return display if len(result) > 4 else result


def parse_button(text):
    b = text[1:-1]
    match b:
        case "oct" | "bksp":
            return (b,)
        case _ if "->" in b:
            old, new = b.split("->")
            return ("replace", old, new)
        case _ if b[0] == "*":
            return ("mul", int(b[1:]))
        case _ if b[0] == "/":
            return ("div", int(b[1:]))
        case _:
            return ("append", b)


def possible_numbers(buttons, max_presses=None):
    """Keeps track of displays already reached so that we do not process the same display twice"""
    all_displays = {"0"}
    new_displays = {"0"}
    presses = 0
    while new_displays and (max_presses is None or presses < max_presses):
        new_displays = {
            button_press(d, b) for d in new_displays for b in buttons
        } - all_displays
        all_displays |= new_displays
        presses += 1
    return {int(d) for d in all_displays}


def main():
    with open(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), "input"),
        "r",
        encoding="utf-8",
    ) as file:
        content = file.read()
    buttons = [parse_button(b) for b in content.split()]

    ##########
    # part 1 #
    ##########
    print("part 1:", sum(possible_numbers(buttons, 3)))

    ##########
    # part 2 #
    ##########
    print("part 2:", sum(possible_numbers(buttons)))


if __name__ == "__main__":
    main()
