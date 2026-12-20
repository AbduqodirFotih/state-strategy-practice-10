# SG5 · Strategy · easy: sorting students (Python)
# Run: python3 sg5_sort.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.


# ======================= GIVEN: do NOT edit =============================
class Student:
    def __init__(self, name, grade, age):
        self.name = name
        self.grade = grade
        self.age = age


STUDENTS = [
    Student("Ali", 85, 20),
    Student("Malika", 92, 19),
    Student("Jasur", 78, 21),
    Student("Dilnoza", 92, 20),
    Student("Bekzod", 85, 19),
]


# ======================= TODAY'S CODE (works, but look at it) ===========
# The order is a string, and every order is an if in one function. "By
# grade, then by name" means one more branch, and a typo in the string
# fails only when someone clicks it.
def sort_legacy(students, by):
    if by == "name":
        return sorted(students, key=lambda s: s.name)
    if by == "grade":
        return sorted(students, key=lambda s: -s.grade)
    if by == "age":
        return sorted(students, key=lambda s: s.age)
    raise ValueError("unknown order: " + by)


# ======================= YOUR CODE ======================================
# Here a strategy is just a FUNCTION: a key. sorted(items, key=k) sorts the
# items by what k returns for each one. Python sorts with keys where JS and
# Java use compare functions; the idea is the same.
def by_name(s):
    """An example strategy (given): A to Z by name."""
    return s.name


def by_grade_desc(s):
    """The higher grade goes first. Tip: a minus sign flips the order."""
    # TODO 1: return the value to sort by, so that the higher grade comes first.
    return -s.grade


def by_age(s):
    """The younger student goes first."""
    # TODO 2: return the value to sort by, so that the younger student comes first.
    return s.age


def sort_students(students, key):
    """Return a NEW list sorted with the key strategy. Do not change the
    list you were given."""
    # TODO 3: return sorted(...) with the key strategy (sorted makes a new list).
    return sorted(students, key=key)


def then_by(first, second):
    """STRETCH: return a NEW key strategy: sort by first; on a tie, by
    second. Tip: Python compares tuples item by item."""
    # STRETCH: return a new function: s -> (first(s), second(s)).
    return lambda s: (first(s), second(s))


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


def names(students):
    return [s.name for s in students]


def run():
    def t1():
        eq(["Malika", "Dilnoza", "Ali", "Bekzod", "Jasur"], names(sorted(STUDENTS, key=by_grade_desc)))
    check("1. by_grade_desc: the higher grade first", False, t1)

    def t2():
        eq(["Malika", "Bekzod", "Ali", "Dilnoza", "Jasur"], names(sorted(STUDENTS, key=by_age)))
    check("2. by_age: the younger student first", False, t2)

    def t3():
        eq(["Ali", "Bekzod", "Dilnoza", "Jasur", "Malika"], names(sort_students(STUDENTS, by_name)))
        eq("Malika", sort_students(STUDENTS, by_grade_desc)[0].name)
    check("3. sort_students uses the strategy you give it", False, t3)

    def t4():
        given = list(STUDENTS)
        before = names(given)
        result = sort_students(given, by_age)
        if result is given:
            raise AssertionError("sort_students returned the same list: return a new one")
        eq(before, names(given))
    check("4. the list you were given stays the same", False, t4)

    def t5():
        for by, key in [("name", by_name), ("grade", by_grade_desc), ("age", by_age)]:
            eq(names(sort_legacy(STUDENTS, by)), names(sort_students(STUDENTS, key)))
        eq("Ali", sort_students(STUDENTS, lambda s: len(s.name))[0].name)
    check("5. the same order as today's code, and a new order with no edits", False, t5)

    def t6():
        eq(["Dilnoza", "Malika", "Ali", "Bekzod", "Jasur"], names(sort_students(STUDENTS, then_by(by_grade_desc, by_name))))
        eq(["Bekzod", "Malika", "Ali", "Dilnoza", "Jasur"], names(sort_students(STUDENTS, then_by(by_age, by_name))))
    check("6. stretch: then_by", True, t6)
    summary()


if __name__ == "__main__":
    run()
