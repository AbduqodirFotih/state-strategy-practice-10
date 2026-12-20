# Practice 10: more State and Strategy

Six more short tasks, three for each pattern, about 10 minutes each. They are a little longer than
Practice 9: the states have three buttons instead of two, and the strategies take numbers, compare things or
build text.

## Before you start

```
node --version     # 18 or newer, for JavaScript
java -version      # 11 or newer, for Java
python3 --version  # 3.8 or newer, for Python (on Windows: python --version)
```

Pick ONE language for the whole class: JavaScript, Java or Python. All three versions have the same tasks
and the same checks.

## How every task works

- JavaScript: one folder per task. You edit one file (named below); `*.test.js` holds the checks.
  Run: `node --test <name>.test.js`
- Java: one file per task with everything in it. Run: `java ST4Player.java` (and so on).
- Python: one file per task with everything in it. Run: `python3 st4_player.py` (on Windows: `python st4_player.py`).
  Python names use snake_case: `eatMushroom` is `eat_mushroom`, `setDiscount` is `set_discount`, and so on.
- Read TODAY'S CODE first. It works, but it has the problem the pattern fixes. In the State tasks it also
  has a bug, and check 5 shows it.
- Edit only the YOUR CODE parts. The checks are the spec: don't change them.
- At the start every check fails with a TODO message. You're done when every check passes.
  Stretch checks show SKIP until you do them.
- Work in pairs: one types, one reads the checks. Swap at every TODO.

## The two patterns, again

- **State:** one class per stage. The object (the context) passes every call to its current state, and the
  state switches the object to the NEXT state itself: `player.state = new Paused()`.
- **Strategy:** one class (or one function) per way of doing a job. The object holds one strategy, and the
  CLIENT chooses or swaps it: `cart.setDiscount(new PercentOff(20))`.

## State

### ST4 · Music player (10 min)
`js/st4-player/player.js`, `java/ST4Player.java` or `python/st4_player.py`

Three buttons: play, pause, stop. Today a pause on a STOPPED player makes the next play say "resumed".
`Stopped` is given as an example state.

- TODO 1: `Playing`: play, pause, stop.
- TODO 2: `Paused`: play (resumes), pause, stop.
- TODO 3: `Player.play()`, `pause()` and `stop()` pass the button on to the current state.
- Stretch: `Buffering`, a new state.

### ST5 · Vending machine (12 min, a little harder)
`js/st5-vending/vending.js`, `java/ST5Vending.java` or `python/st5_vending.py`

Today the machine sells a drink it doesn't have, and the stock goes to -1. `Idle` and the `Machine`
(the context) are given.

- TODO 1: `HasMoney`: one more coin, money back, or a drink. The last drink switches to `SoldOut`.
- TODO 2: `SoldOut`: says no to everything.
- TODO 3: `Machine.refill(count)`: a sold-out machine is back in business.
- Stretch: `buyMany(machine, n)`.

### ST6 · Game hero (10 min)
`js/st6-hero/hero.js`, `java/ST6Hero.java` or `python/st6_hero.py`

Small, big or dead. Today a mushroom brings a dead hero back to life. `Small` and the `Hero` are given.

- TODO 1: `Big`: a hit makes it small again, and costs no life.
- TODO 2: `Dead`: "game over" for everything.
- TODO 3: `Hero.loseLife()`: three lives, then `Dead`.
- Stretch: `Star`: hits do no damage.

## Strategy

### SG4 · Discounts at the till (10 min)
`js/sg4-discount/discount.js`, `java/SG4Discount.java` or `python/sg4_discount.py`

Today every discount is an `if`, and the percent is part of its name. Here a strategy takes its number in
the constructor, so ONE class covers 10 %, 20 % and 30 %. `NoDiscount` is given.

- TODO 1: `PercentOff(percent)`.
- TODO 2: `FixedOff(amount)`, never below 0.
- TODO 3: `Cart.total(prices)` adds up the prices and uses the chosen discount.
- Stretch: `Both(first, second)`, a discount made of two discounts.

### SG5 · Sorting students (10 min)
`js/sg5-sort/sort.js`, `java/SG5Sort.java` or `python/sg5_sort.py`

The strategy is a FUNCTION again: a compare function in JavaScript, a `Comparator` in Java, a `key` in
Python. You use this every time you call `sort`. `byName` is given.

- TODO 1: `byGradeDesc`: the higher grade first.
- TODO 2: `byAge`: the younger student first.
- TODO 3: `sortStudents(students, compare)` returns a NEW sorted list.
- Stretch: `thenBy(first, second)`: a tie on the first goes to the second.

### SG6 · Export formats (10 min)
`js/sg6-export/export.js`, `java/SG6Export.java` or `python/sg6_export.py`

One report, many file formats. `TextFormat` is given.

- TODO 1: `CsvFormat`.
- TODO 2: `HtmlFormat`.
- TODO 3: `Report.export()` uses the chosen format.
- Stretch: `JsonFormat`, a new format that needs no change anywhere else.

## When you finish

Fill in `answers.txt` and send it to your teacher. Unfinished tasks and the stretches are homework.
