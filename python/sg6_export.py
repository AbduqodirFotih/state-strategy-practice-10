# SG6 · Strategy · easy: one report, many file formats (Python)
# Run: python3 sg6_export.py        (Python 3.8 or newer, nothing to install)
# Edit only the YOUR CODE parts. Run again until every line says PASS.


# ======================= GIVEN: do NOT edit =============================
ROWS = [("Ali", 85), ("Malika", 92), ("Jasur", 78)]  # (name, grade)


# ======================= TODAY'S CODE (works, but look at it) ===========
# Every format is an if in one function. A JSON export means editing it
# again, right next to code that already works.
def export_legacy(rows, fmt):
    if fmt == "text":
        return "\n".join(f"{name}: {grade}" for name, grade in rows)
    if fmt == "csv":
        return "\n".join(["name,grade"] + [f"{name},{grade}" for name, grade in rows])
    if fmt == "html":
        return "<ul>" + "".join(f"<li>{name}: {grade}</li>" for name, grade in rows) + "</ul>"
    raise ValueError("unknown format: " + fmt)


# ======================= YOUR CODE ======================================
# Every format has an extension and format(rows), which returns the text.
class TextFormat:
    """An example strategy (given): one "name: grade" line per student."""
    extension = "txt"

    def format(self, rows):
        return "\n".join(f"{name}: {grade}" for name, grade in rows)


class CsvFormat:
    """First the line "name,grade", then one "Ali,85" line per student.
    Lines are joined with "\\n"."""
    extension = "csv"

    def format(self, rows):
        # TODO 1: a list that starts with "name,grade", then f"{name},{grade}" for each row;
        # return "\n".join(lines).
        return "\n".join(["name,grade"] + [f"{name},{grade}" for name, grade in rows])


class HtmlFormat:
    """Start with "<ul>", then "<li>Ali: 85</li>" for each student, then
    "</ul>". All on one line, no spaces between the tags."""
    extension = "html"

    def format(self, rows):
        # TODO 2: "<ul>" + one f"<li>{name}: {grade}</li>" per row + "</ul>".
        return "<ul>" + "".join(f"<li>{name}: {grade}</li>" for name, grade in rows) + "</ul>"


class Report:
    """The context: one report, and the format the user picked."""

    def __init__(self, rows, fmt):  # given
        self.rows = rows
        self.fmt = fmt

    def set_format(self, fmt):  # given: the user picks another one
        self.fmt = fmt

    def file_name(self):  # given
        return "report." + self.fmt.extension

    def export(self):
        """Return the report's rows written in the chosen format."""
        # TODO 3: ask the chosen format: return self.fmt.format(self.rows)
        return self.fmt.format(self.rows)


class JsonFormat:
    """STRETCH: [{"name":"Ali","grade":85},{"name":"Malika","grade":92}]
    with no spaces. Build the text yourself (no json module)."""
    extension = "json"

    def format(self, rows):
        # STRETCH: one {"name":"Ali","grade":85} item per row, joined with ",", inside [ ].
        return "[" + ",".join(f'{{"name":"{name}","grade":{grade}}}' for name, grade in rows) + "]" 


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
        eq("name,grade\nAli,85\nMalika,92\nJasur,78", CsvFormat().format(ROWS))
        eq("name,grade", CsvFormat().format([]))
    check("1. CsvFormat: a header line, then one line per student", False, t1)

    def t2():
        eq("<ul><li>Ali: 85</li><li>Malika: 92</li><li>Jasur: 78</li></ul>", HtmlFormat().format(ROWS))
        eq("<ul></ul>", HtmlFormat().format([]))
    check("2. HtmlFormat: one list item per student", False, t2)

    def t3():
        r = Report(ROWS, TextFormat())
        eq("Ali: 85\nMalika: 92\nJasur: 78", r.export())
        eq("report.txt", r.file_name())
    check("3. the report uses its format", False, t3)

    def t4():
        r = Report(ROWS, TextFormat())
        r.set_format(CsvFormat())
        eq("report.csv", r.file_name())
        eq("name,grade\nAli,85\nMalika,92\nJasur,78", r.export())
        r.set_format(HtmlFormat())
        eq("report.html", r.file_name())
        eq(True, r.export().startswith("<ul><li>Ali: 85</li>"))
    check("4. the user switches the format", False, t4)

    def t5():
        for name, fmt in [("text", TextFormat), ("csv", CsvFormat), ("html", HtmlFormat)]:
            eq(export_legacy(ROWS, name), Report(ROWS, fmt()).export())

        class CountOnly:
            extension = "md"

            def format(self, rows):
                return f"{len(rows)} students"
        r = Report(ROWS, CountOnly())
        eq("3 students", r.export())
        eq("report.md", r.file_name())
    check("5. the same text as today's code, and a new format with no edits", False, t5)

    def t6():
        eq('[{"name":"Ali","grade":85},{"name":"Malika","grade":92},{"name":"Jasur","grade":78}]', JsonFormat().format(ROWS))
        eq("[]", JsonFormat().format([]))
    check("6. stretch: JsonFormat", True, t6)
    summary()


if __name__ == "__main__":
    run()
