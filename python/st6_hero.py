# ST6 · State · easy: a game hero (Python)
# Run: python3 st6_hero.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.


# ======================= TODAY'S CODE (works, but look at it) ===========
# The hero's form is a string, and every action checks it with ifs. One
# case is missing: a mushroom brings a dead hero back to life.
class LegacyHero:
    def __init__(self):
        self.form = "small"
        self.lives = 3

    def eat_mushroom(self):
        if self.form == "big":
            return "already big"
        self.form = "big"
        return "grew big"

    def get_hit(self):
        if self.form == "dead":
            return "game over"
        if self.form == "big":
            self.form = "small"
            return "shrank"
        self.lives -= 1
        if self.lives == 0:
            self.form = "dead"
            return "game over"
        return f"lost a life, {self.lives} left"


# ======================= YOUR CODE ======================================
# Every state has a name, eat_mushroom(hero) and get_hit(hero).
class Small:
    """An example state (given)."""
    name = "small"

    def eat_mushroom(self, hero):
        hero.state = Big()
        return "grew big"

    def get_hit(self, hero):
        return hero.lose_life()


class Big:
    """eat_mushroom: "already big". get_hit: back to Small, "shrank".
    A big hero loses no life."""
    name = "big"

    def eat_mushroom(self, hero):
        # TODO 1: return "already big".
        return "already big"

    def get_hit(self, hero):
        # TODO 1: switch to Small(); return "shrank".
        hero.state = Small()
        return "shrank"


class Dead:
    """Both actions answer "game over" and change nothing."""
    name = "dead"

    def eat_mushroom(self, hero):
        # TODO 2: return "game over".
        return "game over"

    def get_hit(self, hero):
        # TODO 2: return "game over".
        return "game over"


class Hero:
    """The context: given, except lose_life."""

    def __init__(self):
        self.lives = 3
        self.state = Small()

    def status(self):
        return self.state.name

    def eat_mushroom(self):
        return self.state.eat_mushroom(self)

    def get_hit(self):
        return self.state.get_hit(self)

    def lose_life(self):
        """One life less. No lives left: switch to Dead and answer
        "game over". Otherwise answer f"lost a life, {self.lives} left"."""
        # TODO 3: self.lives -= 1. If no lives are left: self.state = Dead();
        # return "game over". Otherwise return f"lost a life, {self.lives} left".
        self.lives -= 1
        if self.lives == 0:
            self.state = Dead()
            return "game over"
        return f"lost a life, {self.lives} left"


class Star:
    """STRETCH: a new state. get_hit: "no damage", nothing changes.
    eat_mushroom: the star ends and the hero is Big, "grew big"."""
    name = "star"

    def eat_mushroom(self, hero):
        # STRETCH: switch to Big(); return "grew big".
        hero.state = Big()
        return "grew big"

    def get_hit(self, hero):
        # STRETCH: return "no damage".
        return "no damage"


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
        h = Hero()
        h.state = Big()
        eq("already big", h.eat_mushroom())
        eq("big", h.status())
        eq("shrank", h.get_hit())
        eq("small", h.status())
        eq(3, h.lives)
    check("1. Big: a mushroom does nothing, a hit makes it small", False, t1)

    def t2():
        h = Hero()
        h.state = Dead()
        eq("game over", h.eat_mushroom())
        eq("game over", h.get_hit())
        eq("dead", h.status())
    check("2. Dead: game over, whatever happens", False, t2)

    def t3():
        h = Hero()
        eq("lost a life, 2 left", h.get_hit())
        eq(2, h.lives)
        eq("small", h.status())
    check("3. a small hero loses a life", False, t3)

    def t4():
        h = Hero()
        eq(["lost a life, 2 left", "lost a life, 1 left", "game over"], [h.get_hit(), h.get_hit(), h.get_hit()])
        eq("dead", h.status())
        eq("game over", h.get_hit())
        eq(0, h.lives)
    check("4. the third hit ends the game", False, t4)

    def t5():
        old = LegacyHero()
        old.get_hit(); old.get_hit(); old.get_hit()
        eq("grew big", old.eat_mushroom())  # today's code: wrong
        h = Hero()
        h.get_hit(); h.get_hit(); h.get_hit()
        eq("game over", h.eat_mushroom())
        eq("dead", h.status())
    check("5. today's bug is gone: no coming back from the dead", False, t5)

    def t6():
        h = Hero()
        h.state = Star()
        eq("no damage", h.get_hit())
        eq(3, h.lives)
        eq("star", h.status())
        eq("grew big", h.eat_mushroom())
        eq("big", h.status())
    check("6. stretch: Star", True, t6)
    summary()


if __name__ == "__main__":
    run()
