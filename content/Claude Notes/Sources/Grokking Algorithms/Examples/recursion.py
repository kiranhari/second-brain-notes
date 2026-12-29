# Examples/recursion.py
# Reproduces the book's own recursion examples from Chapter 3: countdown
# (with and without a base case), greet/greet2/bye call-stack walkthrough,
# and the factorial function, plus correctness self-checks.
# shortcut: demo only, no input validation on types; matches the book's own
# minimal style rather than production-hardened code.


def countdown_broken(i):
    """The book's FIRST version — deliberately has NO base case.
    Calling this for real would recurse forever and eventually raise
    RecursionError in Python. Left unused in __main__ on purpose."""
    print(i)
    countdown_broken(i - 1)


def countdown(i):
    """The book's FIXED version: base case (i <= 1) stops the recursion."""
    print(i)
    if i <= 1:          # base case
        return
    else:                # recursive case
        countdown(i - 1)


def greet2(name):
    print(f"how are you, {name}?")


def bye():
    print("ok bye!")


def greet(name):
    """Reproduces the book's three-function call-stack walkthrough
    (greet -> greet2 -> bye) used to illustrate stack frames."""
    print(f"hello, {name}!")
    greet2(name)
    print("getting ready to say bye...")
    bye()


def fact(x):
    """The book's recursive factorial: x! = x * (x-1)!, base case x == 1."""
    if x == 1:           # base case
        return 1
    else:                 # recursive case
        return x * fact(x - 1)


if __name__ == "__main__":
    # Book's own worked trace: fact(3) = 3 * 2 * 1 = 6
    assert fact(3) == 6
    assert fact(5) == 120
    assert fact(1) == 1          # base-case boundary test

    # countdown / greet run for their printed side effects (matches the book)
    countdown(3)
    greet("maggie")

    print("All recursion.py checks passed.")
