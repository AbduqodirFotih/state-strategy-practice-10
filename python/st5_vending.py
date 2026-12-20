# ST5 · State · medium: a vending machine (Python)
# Run: python3 st5_vending.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.


# ======================= TODAY'S CODE (works, but look at it) ===========
# Every button checks the mode AND the stock with its own ifs. One check is
# missing: the machine sells a drink it no longer has, and the stock goes
# below zero.
class LegacyMachine:
    def __init__(self, stock):
        self.stock = stock
        self.mode = "idle"

    def insert(self):
        if self.mode == "has money":
            return "money already in"
        self.mode = "has money"
        return "money in"

    def press(self):
        if self.mode != "has money":
            return "insert money first"
        self.stock -= 1
        self.mode = "idle"
        return "here is your drink"

    def refund(self):
        if self.mode != "has money":
            return "no money"
        self.mode = "idle"
        return "money returned"


# ======================= YOUR CODE ======================================
# Every state has a name and insert(machine), press(machine), refund(machine).
class Idle:
    """An example state (given): no money inside yet."""
    name = "idle"

    def insert(self, machine):
        machine.state = HasMoney()
        return "money in"

    def press(self, machine):
        return "insert money first"

    def refund(self, machine):
        return "no money"


class HasMoney:
    """The money is inside.
    insert: "money already in". refund: back to Idle, "money returned".
    press: one drink less (machine.stock -= 1), then Idle, or SoldOut if the
    stock is now 0. The answer is "here is your drink"."""
    name = "has money"

    def insert(self, machine):
        # TODO 1: return "money already in".
        return "money already in"

    def press(self, machine):
        # TODO 1: machine.stock -= 1. If the stock is now 0, switch to SoldOut(),
        # otherwise to Idle(). Return "here is your drink".
        machine.stock -= 1
        machine.state = SoldOut() if machine.stock == 0 else Idle()
        return "here is your drink"

    def refund(self, machine):
        # TODO 1: switch to Idle(); return "money returned".
        machine.state = Idle()
        return "money returned"


class SoldOut:
    """No drinks left.
    insert: "sold out, money returned". press: "sold out". refund: "no money"."""
    name = "sold out"

    def insert(self, machine):
        # TODO 2: return "sold out, money returned".
        return "sold out, money returned"

    def press(self, machine):
        # TODO 2: return "sold out".
        return "sold out"

    def refund(self, machine):
        # TODO 2: return "no money".
        return "no money"


class Machine:
    """The context: given, except refill."""

    def __init__(self, stock):
        self.stock = stock
        self.state = Idle() if stock > 0 else SoldOut()

    def status(self):
        return self.state.name

    def insert(self):
        return self.state.insert(self)

    def press(self):
        return self.state.press(self)

    def refund(self):
        return self.state.refund(self)

    def refill(self, count):
        """Add count drinks to the stock. If the machine was sold out, it
        becomes Idle again. Any other state stays as it is."""
        # TODO 3: add count to self.stock. If self.state is a SoldOut
        # (isinstance(self.state, SoldOut)), switch to Idle().
        self.stock += count
        if isinstance(self.state, SoldOut):
            self.state = Idle()


def buy_many(machine, n):
    """STRETCH: buy n drinks in a row (insert, then press, n times). Return
    how many drinks you really got."""
    # STRETCH: n times: machine.insert(), then machine.press(). Count the
    # answers that are "here is your drink" and return the count.
    count = 0
    for _ in range(n):
        machine.insert()
        if machine.press() == "here is your drink":
            count += 1
    return count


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
        m = Machine(2)
        m.state = HasMoney()
        eq("money already in", m.state.insert(m))
        eq("money returned", m.state.refund(m))
        eq("idle", m.status())
        eq(2, m.stock)
    check("1. HasMoney: one more coin, or money back", False, t1)

    def t2():
        m = Machine(2)
        m.state = HasMoney()
        eq("here is your drink", m.state.press(m))
        eq(1, m.stock)
        eq("idle", m.status())
        m.insert()
        eq("here is your drink", m.press())
        eq(0, m.stock)
        eq("sold out", m.status())
    check("2. HasMoney: press gives a drink; the last one sells out", False, t2)

    def t3():
        m = Machine(0)
        eq("sold out", m.status())
        eq("sold out, money returned", m.insert())
        eq("sold out", m.press())
        eq("no money", m.refund())
        eq("sold out", m.status())
    check("3. SoldOut says no to everything", False, t3)

    def t4():
        m = Machine(0)
        m.refill(3)
        eq("idle", m.status())
        eq(3, m.stock)
        m.insert()
        eq("here is your drink", m.press())
        eq(2, m.stock)
        m2 = Machine(1)
        m2.insert()
        m2.refill(2)
        eq("has money", m2.status())
        eq(3, m2.stock)
    check("4. refill brings a sold-out machine back, and keeps your money", False, t4)

    def t5():
        old = LegacyMachine(1)
        old.insert()
        old.press()
        old.insert()
        eq("here is your drink", old.press())  # today's code: wrong
        eq(-1, old.stock)
        m = Machine(1)
        m.insert()
        m.press()
        eq("sold out, money returned", m.insert())
        eq("sold out", m.press())
        eq(0, m.stock)
    check("5. today's bug is gone: no drink from an empty machine", False, t5)

    def t6():
        m = Machine(3)
        eq(3, buy_many(m, 5))
        eq("sold out", m.status())
        eq(2, buy_many(Machine(4), 2))
    check("6. stretch: buy_many", True, t6)
    summary()


if __name__ == "__main__":
    run()
