# ST4 · State · easy: a music player (Python)
# Run: python3 st4_player.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.


# ======================= TODAY'S CODE (works, but look at it) ===========
# Every button checks the mode with its own ifs. One case is missing:
# pausing a STOPPED player sets it to "paused", so the next play says
# "resumed" for a song that never started.
class LegacyPlayer:
    def __init__(self):
        self.mode = "stopped"

    def play(self):
        if self.mode == "playing":
            return "already playing"
        was = self.mode
        self.mode = "playing"
        return "resumed" if was == "paused" else "playing"

    def pause(self):
        if self.mode == "paused":
            return "already paused"
        self.mode = "paused"
        return "paused"

    def stop(self):
        if self.mode == "stopped":
            return "already stopped"
        self.mode = "stopped"
        return "stopped"


# ======================= YOUR CODE ======================================
# Every state has a name and play(player), pause(player), stop(player).
# A state answers with a message and switches the player to the next state
# itself, like this: player.state = Playing()
class Stopped:
    """An example state (given)."""
    name = "stopped"

    def play(self, player):
        player.state = Playing()
        return "playing"

    def pause(self, player):
        return "nothing to pause"

    def stop(self, player):
        return "already stopped"


class Playing:
    """play: "already playing". pause: switch to Paused, "paused".
    stop: switch to Stopped, "stopped"."""
    name = "playing"

    def play(self, player):
        # TODO 1: return "already playing".
        return "already playing"

    def pause(self, player):
        # TODO 1: switch: player.state = Paused(); then return "paused".
        player.state = Paused()
        return "paused"

    def stop(self, player):
        # TODO 1: switch to Stopped(); return "stopped".
        player.state = Stopped()
        return "stopped"


class Paused:
    """play: switch to Playing, "resumed". pause: "already paused".
    stop: switch to Stopped, "stopped"."""
    name = "paused"

    def play(self, player):
        # TODO 2: switch to Playing(); return "resumed".
        player.state = Playing()
        return "resumed"

    def pause(self, player):
        # TODO 2: return "already paused".
        return "already paused"

    def stop(self, player):
        # TODO 2: switch to Stopped(); return "stopped".
        player.state = Stopped()
        return "stopped"


class Player:
    """The context: it keeps the current state and passes every button to it."""

    def __init__(self):  # given
        self.state = Stopped()

    def status(self):  # given
        return self.state.name

    def play(self):
        # TODO 3: pass the button on to the state: return self.state.play(self)
        return self.state.play(self)

    def pause(self):
        # TODO 3: the same for pause.
        return self.state.pause(self)

    def stop(self):
        # TODO 3: the same for stop.
        return self.state.stop(self)


class Buffering:
    """STRETCH: a new state. play and pause: "wait, loading".
    stop: switch to Stopped, "stopped"."""
    name = "buffering"

    def play(self, player):
        # STRETCH: return "wait, loading".
        return "wait, loading"

    def pause(self, player):
        # STRETCH: return "wait, loading".
        return "wait, loading"

    def stop(self, player):
        # STRETCH: switch to Stopped(); return "stopped".
        player.state = Stopped()
        return "stopped"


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
        p = Player()
        p.state = Playing()
        eq("already playing", p.state.play(p))
        eq("paused", p.state.pause(p))
        eq("paused", p.status())
        p.state = Playing()
        eq("stopped", p.state.stop(p))
        eq("stopped", p.status())
    check("1. Playing: pause and stop", False, t1)

    def t2():
        p = Player()
        p.state = Paused()
        eq("already paused", p.state.pause(p))
        eq("resumed", p.state.play(p))
        eq("playing", p.status())
        p.state = Paused()
        eq("stopped", p.state.stop(p))
        eq("stopped", p.status())
    check("2. Paused: resume and stop", False, t2)

    def t3():
        p = Player()
        eq(["playing", "paused", "resumed", "stopped"], [p.play(), p.pause(), p.play(), p.stop()])
    check("3. the player passes every button to its state", False, t3)

    def t4():
        p = Player()
        eq("nothing to pause", p.pause())
        eq("already stopped", p.stop())
        eq("stopped", p.status())
        p.play()
        eq("already playing", p.play())
        eq("playing", p.status())
    check("4. a wrong button changes nothing", False, t4)

    def t5():
        old = LegacyPlayer()
        old.pause()
        eq("resumed", old.play())  # today's code: wrong, the song never started
        p = Player()
        p.pause()
        eq("playing", p.play())
    check("5. today's bug is gone: pause on a stopped player", False, t5)

    def t6():
        p = Player()
        p.state = Buffering()
        eq("wait, loading", p.play())
        eq("wait, loading", p.pause())
        eq("stopped", p.stop())
        eq("stopped", p.status())
    check("6. stretch: Buffering", True, t6)
    summary()


if __name__ == "__main__":
    run()
