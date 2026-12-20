# SG4 · Strategy · easy: discounts at the till (Python)
# Run: python3 sg4_discount.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.


# ======================= TODAY'S CODE (works, but look at it) ===========
# Every discount is an if, and the numbers are part of the names: a 20 %
# sale means a new "percent20" branch, and a new one for every sale after.
def price_legacy(total, kind):
    if kind == "none":
        return total
    if kind == "percent10":
        return total - total * 10 // 100
    if kind == "student":
        return max(0, total - 15000)
    raise ValueError("unknown discount: " + kind)


# ======================= YOUR CODE ======================================
# Every discount has apply(total), which returns the new total in so'm. A
# strategy can take its numbers in the constructor, so ONE class covers
# every percent.
class NoDiscount:
    """An example strategy (given): no discount."""

    def apply(self, total):
        return total


class PercentOff:
    """The total minus percent % of it. Use // so the answer stays a whole number."""

    def __init__(self, percent):  # given
        self.percent = percent

    def apply(self, total):
        # TODO 1: percent % of the total is total * self.percent // 100. Return the total minus that.
        return total - total * self.percent // 100


class FixedOff:
    """The total minus the amount, but never below 0."""

    def __init__(self, amount):  # given
        self.amount = amount

    def apply(self, total):
        # TODO 2: the total minus self.amount, but never below 0 (max helps).
        return max(0, total - self.amount)


class Cart:
    """The context: it holds ONE discount and uses it."""

    def __init__(self, discount):  # given
        self.discount = discount

    def set_discount(self, discount):  # given: the cashier picks another one
        self.discount = discount

    def total(self, prices):
        """Add up the prices, then apply the discount to the sum."""
        # TODO 3: add up the prices (sum helps), then return self.discount.apply(...).
        return self.discount.apply(sum(prices))


class Both:
    """STRETCH: a discount made of two discounts: apply the first one, then
    the second one to what is left."""

    def __init__(self, first, second):  # given
        self.first = first
        self.second = second

    def apply(self, total):
        # STRETCH: apply first to the total, then apply second to the result.
        return self.second.apply(self.first.apply(total))


# ======================= CHECKS: do NOT edit ============================
_counts = {"pass": 0, "fail": 0, "skip": 0}


def eq(expected, actual):
    if expected != actual:
        raise AssertionError(f"expected <{expected!r}> but got <{actual!r}>")


def same(a, b, what):
    if a is not b:
        raise AssertionError(what)


def check(name, stretch, fn):
    try:
        fn()
        _counts["pass"] += 1
        print(f"PASS  {name}")
    except NotImplementedError as e:
        if stretch:
            _counts["skip"] += 1
            print(f"SKIP  {name} (stretch not done)")
        else:
            _counts["fail"] += 1
            print(f"FAIL  {name}  -> {e}")
    except Exception as e:
        _counts["fail"] += 1
        print(f"FAIL  {name}  -> {type(e).__name__}: {e}")


def summary():
    print()
    print(f"{_counts['pass']} passed, {_counts['fail']} failed, {_counts['skip']} skipped")


def run():
    def t1():
        eq(180000, PercentOff(10).apply(200000))
        eq(40000, PercentOff(50).apply(80000))
        eq(5000, PercentOff(0).apply(5000))
    check("1. PercentOff: any percent, one class", False, t1)

    def t2():
        eq(85000, FixedOff(15000).apply(100000))
        eq(0, FixedOff(15000).apply(10000))
    check("2. FixedOff: never below 0", False, t2)

    def t3():
        eq(100000, Cart(NoDiscount()).total([50000, 30000, 20000]))
        eq(80000, Cart(PercentOff(20)).total([50000, 30000, 20000]))
        eq(0, Cart(NoDiscount()).total([]))
    check("3. the cart uses its discount", False, t3)

    def t4():
        cart = Cart(NoDiscount())
        cart.set_discount(FixedOff(15000))
        eq(85000, cart.total([100000]))
        cart.set_discount(PercentOff(25))
        eq(75000, cart.total([60000, 40000]))
    check("4. the cashier switches the discount", False, t4)

    def t5():
        for total in [0, 10000, 200000]:
            eq(price_legacy(total, "none"), NoDiscount().apply(total))
            eq(price_legacy(total, "percent10"), PercentOff(10).apply(total))
            eq(price_legacy(total, "student"), FixedOff(15000).apply(total))
        eq(70000, PercentOff(30).apply(100000))
    check("5. the same prices as today's code, and a new sale with no edits", False, t5)

    def t6():
        eq(165000, Both(PercentOff(10), FixedOff(15000)).apply(200000))
        eq(166500, Both(FixedOff(15000), PercentOff(10)).apply(200000))
    check("6. stretch: Both, and the order matters", True, t6)
    summary()


if __name__ == "__main__":
    run()
