# 🐍 Python Interview Guide — 500 Questions & Answers

> 📘 Every question has a clear answer and a **practical example**.
> 🎯 Levels: 🟢 Basic (1–150) · 🟡 Intermediate (151–350) · 🔴 Advanced (351–500)

---

# 🟢 PART 1: BASIC LEVEL (Questions 1–150)

## 📌 Section 1: Python Fundamentals (1–20)

### 1️⃣ Q1. What is Python? Explain its features.
💡 **Answer:** Python is a high-level, general-purpose, interpreted, object-oriented language created by Guido van Rossum (1991).
✨ **Features:** simple syntax, interpreted, dynamically typed, portable, huge standard library, supports OOP/functional/procedural styles, free & open source, garbage collected.
```python
print("Hello, Python! 🐍")
```

### 2️⃣ Q2. Why is Python called an interpreted language?
💡 Source code is compiled to bytecode and then executed line by line by the Python Virtual Machine (PVM); you don't produce a standalone machine-code executable.
```python
x = 10
print(x)   # runs immediately, no separate compile step by the user
```

### 3️⃣ Q3. Advantages and disadvantages of Python?
✅ **Advantages:** easy to learn, readable, huge libraries (NumPy, Django), cross-platform, great community.
❌ **Disadvantages:** slower than C/Java, high memory use, weak in mobile development, GIL limits CPU-bound threads, runtime errors due to dynamic typing.

### 4️⃣ Q4. Compiled vs interpreted languages?
| ⚙️ Compiled (C, C++) | 🧾 Interpreted (Python, JS) |
|---|---|
| Whole program → machine code before run | Executed line by line at runtime |
| Faster execution | Slower execution |
| Errors found at compile time | Errors found at runtime |

### 5️⃣ Q5. Applications of Python?
🌐 Web (Django, Flask) · 📊 Data science · 🤖 AI/ML · 🔧 Automation/scripting · 🎮 Games (Pygame) · 🔐 Cybersecurity · 🧪 Scientific computing · 🖥️ Desktop apps · 🔌 IoT.

### 6️⃣ Q6. What is a dynamically typed language?
💡 The type is decided at **runtime**; you don't declare it.
```python
x = 5        # int
x = "hello"  # now str — allowed
```

### 7️⃣ Q7. What is a strongly typed language?
💡 Python does not silently mix incompatible types; you must convert explicitly.
```python
# "5" + 3   → TypeError
print("5" + str(3))   # '53'
print(int("5") + 3)   # 8
```

### 8️⃣ Q8. Python 2 vs Python 3?
| Feature | Python 2 | Python 3 |
|---|---|---|
| print | statement `print "a"` | function `print("a")` |
| Division | `5/2 = 2` | `5/2 = 2.5` |
| Strings | ASCII default | Unicode default |
| Support | ❌ ended 2020 | ✅ active |

### 9️⃣ Q9. What is PEP 8?
💡 Python Enhancement Proposal 8 — the official **style guide**: 4-space indentation, `snake_case` for functions/variables, `CamelCase` for classes, max line ≈ 79 chars.
```python
def calculate_total(price, tax):   # ✅ PEP 8 style
    return price + tax
```

### 🔟 Q10. What is the Python interpreter?
💡 The program that reads your code, converts it to bytecode and executes it (CPython by default). Run `python file.py` or type `python` for the REPL.

### 1️⃣1️⃣ Q11. What is CPython?
💡 The **reference implementation** of Python, written in C. It is the standard one you download from python.org.

### 1️⃣2️⃣ Q12. What are Jython, IronPython and PyPy?
☕ **Jython** – runs on the JVM (Java integration).
🪟 **IronPython** – runs on .NET/CLR.
🚀 **PyPy** – uses a JIT compiler; often much faster than CPython.

### 1️⃣3️⃣ Q13. Interactive mode vs script mode?
💻 **Interactive:** type commands in the REPL, instant result.
📄 **Script:** write code in a `.py` file and run `python file.py`.
```python
>>> 2 + 3      # interactive
5
```

### 1️⃣4️⃣ Q14. What is indentation and why is it important?
💡 Python uses indentation (whitespace) to define blocks instead of `{}`. Wrong indentation → `IndentationError`.
```python
if True:
    print("Inside block")   # indented
```

### 1️⃣5️⃣ Q15. What are keywords?
🔑 Reserved words with special meaning (`if`, `else`, `for`, `def`, `class`, `True`, `None`…). Cannot be used as names.
```python
import keyword
print(keyword.kwlist)
```

### 1️⃣6️⃣ Q16. What are identifiers?
🏷️ Names given to variables, functions, classes. Rules: start with letter/underscore, contain letters/digits/underscore, case-sensitive, not a keyword.
```python
user_name = "Ali"   # valid
# 1name = "x"       # invalid
```

### 1️⃣7️⃣ Q17. What are literals?
💡 Fixed values written directly in code.
```python
10        # int literal
3.14      # float literal
"hi"      # string literal
True      # boolean literal
None      # special literal
[1, 2]    # list literal
```

### 1️⃣8️⃣ Q18. Statement vs expression?
📝 **Expression** produces a value (`2 + 3`). **Statement** performs an action (`x = 5`, `if`, `for`).
```python
y = (2 + 3) * 4   # expression on right, assignment statement overall
```

### 1️⃣9️⃣ Q19. Syntax errors vs runtime errors?
🚫 **Syntax error:** code violates grammar; program never starts.
💥 **Runtime error:** happens during execution.
```python
# print("hi"        → SyntaxError
print(10 / 0)       # ZeroDivisionError (runtime)
```

### 2️⃣0️⃣ Q20. Purpose of `if __name__ == "__main__":`?
💡 Runs code only when the file is executed directly, not when imported as a module.
```python
def main():
    print("Running directly")

if __name__ == "__main__":
    main()
```

---

## 📦 Section 2: Variables and Data Types (21–40)

### 2️⃣1️⃣ Q21. What is a variable?
💡 A name that refers to an object stored in memory.
```python
age = 25
name = "Sara"
```

### 2️⃣2️⃣ Q22. How does Python store variables internally?
🧠 Variables are **references (labels)** to objects on the heap. Assignment binds a name to an object; multiple names can point to the same object.
```python
a = [1, 2]
b = a
print(a is b)   # True – same object
```

### 2️⃣3️⃣ Q23. Built-in data types?
🔢 Numeric: `int, float, complex` · 🔤 Text: `str` · 📚 Sequence: `list, tuple, range` · 🗂️ Mapping: `dict` · 🎯 Set: `set, frozenset` · ✅ Boolean: `bool` · 📦 Binary: `bytes, bytearray, memoryview` · 🚫 `NoneType`.

### 2️⃣4️⃣ Q24. Mutable vs immutable?
🔄 **Mutable** (can change in place): list, dict, set.
🔒 **Immutable:** int, float, str, tuple, frozenset, bool.
```python
l = [1, 2]; l[0] = 9     # OK
s = "abc"
# s[0] = "x"             # TypeError
```

### 2️⃣5️⃣ Q25. Explain int, float, complex, bool.
```python
a = 10          # int  (unlimited size)
b = 3.14        # float
c = 2 + 3j      # complex (c.real, c.imag)
d = True        # bool (subclass of int: True == 1)
print(type(a), type(b), type(c), type(d))
```

### 2️⃣6️⃣ Q26. What is type casting?
🔁 Converting one type to another using `int()`, `float()`, `str()`, `list()`…
```python
print(int("42"), float(3), str(99), list("abc"))
```

### 2️⃣7️⃣ Q27. Implicit type conversion?
🤖 Python converts automatically to avoid data loss.
```python
print(5 + 2.5)   # 7.5 (int → float)
```

### 2️⃣8️⃣ Q28. Explicit type conversion?
👤 The programmer converts manually.
```python
age = int("30")
print(age + 1)   # 31
```

### 2️⃣9️⃣ Q29. `type()` vs `isinstance()`?
💡 `type()` returns exact type; `isinstance()` also respects inheritance (preferred).
```python
print(type(True) == int)        # False
print(isinstance(True, int))    # True (bool inherits int)
```

### 3️⃣0️⃣ Q30. `None` vs `False`?
💡 `None` = absence of value (`NoneType`); `False` = boolean value. Both are falsy but `None == False` is `False`.
```python
print(None == False, bool(None))   # False False
```

### 3️⃣1️⃣ Q31. `is` vs `==`?
🔍 `==` compares **values**; `is` compares **identity** (same object).
```python
a = [1, 2]; b = [1, 2]
print(a == b, a is b)   # True False
```

### 3️⃣2️⃣ Q32. Use of `id()`?
🆔 Returns the unique identity (memory address in CPython) of an object.
```python
x = 10
print(id(x))
```

### 3️⃣3️⃣ Q33. Object vs variable?
💡 **Object** = actual data in memory (has type, value, identity). **Variable** = name that references it.

### 3️⃣4️⃣ Q34. Truthy and falsy values?
❌ **Falsy:** `0, 0.0, "", [], (), {}, set(), None, False`. ✅ Everything else is truthy.
```python
if []: print("yes")
else: print("empty list is falsy")
```

### 3️⃣5️⃣ Q35. Dynamic memory allocation?
💡 Memory for objects is allocated at runtime on the private heap by Python's memory manager and freed automatically.
```python
data = [0] * 1000   # allocated when executed
```

### 3️⃣6️⃣ Q36. Variable scope?
🔭 The region where a name is accessible: Local, Enclosing, Global, Built-in (LEGB).

### 3️⃣7️⃣ Q37. Local, global, nonlocal?
```python
x = "global"
def outer():
    y = "enclosing"
    def inner():
        nonlocal y
        z = "local"
        y = "changed"
    inner()
    print(y)       # changed
outer()
```

### 3️⃣8️⃣ Q38. Variable unpacking?
📤 Assigning elements of an iterable to variables.
```python
a, b, c = [1, 2, 3]
first, *rest = [1, 2, 3, 4]
print(rest)   # [2, 3, 4]
```

### 3️⃣9️⃣ Q39. Multiple assignment?
```python
x = y = z = 0
a, b = 1, 2
a, b = b, a      # swap
```

### 4️⃣0️⃣ Q40. Shallow vs deep immutability?
🔒 Shallow: the container itself can't change (tuple), but may hold mutable objects. Deep: nothing inside can change either.
```python
t = (1, [2, 3])
t[1].append(4)    # allowed!
print(t)          # (1, [2, 3, 4])
```

---

## ➕ Section 3: Operators and Conditional Statements (41–55)

### 4️⃣1️⃣ Q41. What are operators?
💡 Symbols that perform operations on operands: arithmetic, comparison, logical, assignment, bitwise, membership, identity.

### 4️⃣2️⃣ Q42. Arithmetic operators?
```python
a, b = 7, 2
print(a + b, a - b, a * b, a / b)   # 9 5 14 3.5
print(a // b, a % b, a ** b)        # 3 1 49
```

### 4️⃣3️⃣ Q43. Comparison operators?
`==  !=  >  <  >=  <=` → return bool.
```python
print(5 > 3, 5 == 5.0, 3 != 4)
```

### 4️⃣4️⃣ Q44. Logical operators?
```python
print(True and False, True or False, not True)
print(0 or "default")    # 'default' (short-circuit)
```

### 4️⃣5️⃣ Q45. Assignment operators?
`= += -= *= /= //= %= **= &= |= ^= >>= <<=`
```python
x = 5; x += 3; x *= 2
print(x)   # 16
```

### 4️⃣6️⃣ Q46. Bitwise operators?
```python
a, b = 5, 3         # 101, 011
print(a & b, a | b, a ^ b, ~a, a << 1, a >> 1)  # 1 7 6 -6 10 2
```

### 4️⃣7️⃣ Q47. Membership operators?
`in`, `not in`
```python
print("a" in "cat", 5 not in [1, 2])
```

### 4️⃣8️⃣ Q48. Identity operators?
`is`, `is not` — compare object identity.
```python
x = None
print(x is None)
```

### 4️⃣9️⃣ Q49. Operator precedence?
📊 Order of evaluation: `()` → `**` → unary `+ - ~` → `* / // %` → `+ -` → shifts → `&` → `^` → `|` → comparisons → `not` → `and` → `or`.
```python
print(2 + 3 * 4 ** 2)   # 50
```

### 5️⃣0️⃣ Q50. Operator associativity?
↔️ Direction for same-precedence operators. Most are left-to-right; `**` is right-to-left.
```python
print(2 ** 3 ** 2)   # 512  (2 ** 9)
print(10 - 5 - 2)    # 3
```

### 5️⃣1️⃣ Q51. `and` vs `&`?
`and` = logical (short-circuit, works on truthiness); `&` = bitwise (works on bits/sets).
```python
print(6 and 3)   # 3
print(6 & 3)     # 2
```

### 5️⃣2️⃣ Q52. `or` vs `|`?
```python
print(0 or 5)    # 5 (logical)
print(4 | 1)     # 5 (bitwise)
print({1,2} | {3})   # set union
```

### 5️⃣3️⃣ Q53. Use of `pass`?
🕳️ Null statement — placeholder where code is syntactically required.
```python
def todo():
    pass
```

### 5️⃣4️⃣ Q54. `break`, `continue`, `pass`?
```python
for i in range(5):
    if i == 1: continue   # skip this iteration
    if i == 3: break      # exit loop
    if i == 2: pass       # does nothing
    print(i)              # 0 2
```

### 5️⃣5️⃣ Q55. Ternary operator?
```python
age = 20
status = "Adult" if age >= 18 else "Minor"
```

---

## 🔁 Section 4: Loops and Control Flow (56–70)

### 5️⃣6️⃣ Q56. What are loops?
♻️ Structures to repeat code: `for` and `while`.

### 5️⃣7️⃣ Q57. `for` vs `while`?
`for` iterates over a sequence (known count); `while` repeats while a condition is true.
```python
for i in range(3): print(i)
n = 3
while n > 0:
    print(n); n -= 1
```

### 5️⃣8️⃣ Q58. `range()` function?
💡 Generates an immutable sequence of numbers lazily.
```python
print(list(range(5)))   # [0,1,2,3,4]
```

### 5️⃣9️⃣ Q59. `range(start, stop, step)`?
```python
print(list(range(2, 10, 2)))   # [2,4,6,8]
print(list(range(10, 0, -3)))  # [10,7,4,1]
```

### 6️⃣0️⃣ Q60. Nested loop?
```python
for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end=" ")
    print()
```

### 6️⃣1️⃣ Q61. Infinite loop?
♾️ A loop that never ends.
```python
while True:
    break   # without this it never stops
```

### 6️⃣2️⃣ Q62. How to stop an infinite loop?
Use `break`, change the condition, raise an exception, or press **Ctrl + C** (KeyboardInterrupt) in the terminal.

### 6️⃣3️⃣ Q63. Loop control flow?
💡 Statements that alter loop execution: `break`, `continue`, `else`, `return`.

### 6️⃣4️⃣ Q64. `else` with `for`?
The `else` runs only if the loop finishes **without** `break`.
```python
for i in range(3):
    if i == 5: break
else:
    print("No break happened")
```

### 6️⃣5️⃣ Q65. `else` with `while`?
```python
n = 0
while n < 3:
    n += 1
else:
    print("while completed normally")
```

### 6️⃣6️⃣ Q66. `break` inside nested loops?
Yes, but it only exits the **innermost** loop.
```python
for i in range(3):
    for j in range(3):
        if j == 1: break
        print(i, j)
```

### 6️⃣7️⃣ Q67. `continue` in nested loops?
Skips to the next iteration of the innermost loop only.
```python
for i in range(2):
    for j in range(3):
        if j == 1: continue
        print(i, j)
```

### 6️⃣8️⃣ Q68. Iteration vs recursion?
🔁 Iteration uses loops (less memory). 🪞 Recursion has a function call itself (cleaner for trees/divide-and-conquer, uses stack).

### 6️⃣9️⃣ Q69. Iterate multiple sequences simultaneously?
```python
names = ["A", "B"]; ages = [20, 30]
for n, a in zip(names, ages):
    print(n, a)
```

### 7️⃣0️⃣ Q70. `enumerate()`?
🔢 Gives index and value.
```python
for i, v in enumerate(["x", "y"], start=1):
    print(i, v)
```

---

## 🔤 Section 5: String Handling (71–90)

### 7️⃣1️⃣ Q71. What is a string?
💡 An immutable sequence of Unicode characters.
```python
s = "Python"
```

### 7️⃣2️⃣ Q72. Why are strings immutable?
🔒 For hashability (usable as dict keys), thread safety, memory sharing/interning and security.
```python
s = "abc"
s2 = s.upper()    # new string; s unchanged
```

### 7️⃣3️⃣ Q73. How to create a string?
```python
a = 'single'; b = "double"; c = '''multi
line'''; d = str(123)
```

### 7️⃣4️⃣ Q74. String indexing?
```python
s = "Python"
print(s[0], s[3])   # P h
```

### 7️⃣5️⃣ Q75. String slicing?
`s[start:stop:step]`
```python
s = "Python"
print(s[1:4], s[::2], s[::-1])   # yth Pto nohtyP
```

### 7️⃣6️⃣ Q76. Positive and negative indexing?
➡️ Positive starts at 0 from left; ⬅️ negative starts at -1 from right.
```python
s = "Python"; print(s[-1], s[-3])   # n h
```

### 7️⃣7️⃣ Q77. Concatenation?
```python
print("Hello" + " " + "World")
```

### 7️⃣8️⃣ Q78. Repetition?
```python
print("ab" * 3)   # ababab
```

### 7️⃣9️⃣ Q79. `split()` vs `join()`?
✂️ `split` string → list. 🔗 `join` list → string.
```python
words = "a b c".split()
print("-".join(words))   # a-b-c
```

### 8️⃣0️⃣ Q80. `strip()`, `lstrip()`, `rstrip()`?
```python
s = "  hi  "
print(s.strip(), s.lstrip(), s.rstrip(), sep="|")
```

### 8️⃣1️⃣ Q81. `find()` vs `index()`?
`find` returns -1 if absent; `index` raises `ValueError`.
```python
print("hello".find("z"))   # -1
```

### 8️⃣2️⃣ Q82. `replace()` vs `translate()`?
`replace` swaps substrings; `translate` maps characters via a table (faster for many single-char swaps).
```python
print("hello".replace("l", "L"))
print("abc".translate(str.maketrans("abc", "xyz")))
```

### 8️⃣3️⃣ Q83. `upper()`, `lower()`, `title()`, `capitalize()`?
```python
s = "hello wORLD"
print(s.upper(), s.lower(), s.title(), s.capitalize())
```

### 8️⃣4️⃣ Q84. `isalpha()`, `isdigit()`, `isalnum()`?
```python
print("abc".isalpha(), "123".isdigit(), "a1".isalnum())
```

### 8️⃣5️⃣ Q85. String formatting?
🎨 Inserting values into strings (`%`, `format()`, f-strings).

### 8️⃣6️⃣ Q86. `%` vs `format()` vs f-strings?
```python
n, p = "Ali", 3.14159
print("%s %.2f" % (n, p))
print("{} {:.2f}".format(n, p))
print(f"{n} {p:.2f}")       # ✅ fastest & most readable
```

### 8️⃣7️⃣ Q87. Escape characters?
`\n` newline, `\t` tab, `\\` backslash, `\'` quote.
```python
print("Line1\nLine2\tTabbed")
```

### 8️⃣8️⃣ Q88. Raw strings?
Prefix `r` — backslashes are literal (great for regex/paths).
```python
print(r"C:\new\table")
```

### 8️⃣9️⃣ Q89. Unicode in Python?
🌍 Python 3 strings are Unicode, supporting every language and emoji.
```python
print("नमस्ते 😀", ord("A"), chr(9731))
```

### 9️⃣0️⃣ Q90. Encoding vs decoding?
`encode()` str → bytes; `decode()` bytes → str.
```python
b = "héllo".encode("utf-8")
print(b, b.decode("utf-8"))
```

---

## 📋 Section 6: List Data Structure (91–110)

### 9️⃣1️⃣ Q91. What is a list?
💡 Ordered, mutable, allows duplicates, can hold mixed types.
```python
nums = [1, "a", 3.5]
```

### 9️⃣2️⃣ Q92. Features of a list?
✔️ Ordered · ✔️ Mutable · ✔️ Indexed · ✔️ Duplicates allowed · ✔️ Heterogeneous · ✔️ Dynamic size.

### 9️⃣3️⃣ Q93. Why are lists mutable?
Their elements are stored as references in a dynamic array, so items can be reassigned/added/removed in place.
```python
l = [1, 2]; l[0] = 100
```

### 9️⃣4️⃣ Q94. Create an empty list?
```python
a = []; b = list()
```

### 9️⃣5️⃣ Q95. List indexing?
```python
l = [10, 20, 30]; print(l[0], l[-1])
```

### 9️⃣6️⃣ Q96. List slicing?
```python
l = [0, 1, 2, 3, 4]
print(l[1:4], l[::-1], l[:2])
```

### 9️⃣7️⃣ Q97. `append()` vs `extend()`?
```python
a = [1]; a.append([2, 3]); print(a)   # [1, [2, 3]]
b = [1]; b.extend([2, 3]); print(b)   # [1, 2, 3]
```

### 9️⃣8️⃣ Q98. `insert()` vs `append()`?
`append` adds at end; `insert(i, x)` adds at index.
```python
l = [1, 3]; l.insert(1, 2); print(l)   # [1,2,3]
```

### 9️⃣9️⃣ Q99. `remove()` vs `pop()`?
`remove(value)` deletes by value; `pop(index)` deletes by index and returns it.
```python
l = [5, 6, 7]; l.remove(6); print(l.pop())   # 7
```

### 1️⃣0️⃣0️⃣ Q100. `del` vs `clear()`?
`del` removes items/slices (or the variable itself); `clear()` empties the list.
```python
l = [1, 2, 3]; del l[0]; l.clear(); print(l)   # []
```

### 1️⃣0️⃣1️⃣ Q101. `sort()` vs `sorted()`?
`sort()` in place, returns None; `sorted()` returns a new list and works on any iterable.
```python
l = [3, 1, 2]
print(sorted(l), l)   # [1,2,3] [3,1,2]
l.sort(reverse=True)
```

### 1️⃣0️⃣2️⃣ Q102. List comprehension?
```python
squares = [x**2 for x in range(5) if x % 2 == 0]
```

### 1️⃣0️⃣3️⃣ Q103. Nested list comprehension?
```python
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
flat = [x for row in matrix for x in row]
```

### 1️⃣0️⃣4️⃣ Q104. How to copy a list?
```python
a = [1, 2]
b = a.copy(); c = a[:]; d = list(a)
```

### 1️⃣0️⃣5️⃣ Q105. Shallow vs deep copy?
```python
import copy
a = [[1], [2]]
s = copy.copy(a); d = copy.deepcopy(a)
a[0].append(9)
print(s[0], d[0])   # [1, 9] [1]
```

### 1️⃣0️⃣6️⃣ Q106. List unpacking?
```python
a, b, *rest = [1, 2, 3, 4]
print(*[1, 2, 3])   # unpacks into print(1, 2, 3)
```

### 1️⃣0️⃣7️⃣ Q107. List multiplication?
```python
print([0] * 3)     # [0,0,0]
# ⚠️ [[0]*2]*2 creates references to the same inner list
```

### 1️⃣0️⃣8️⃣ Q108. List vs array?
📋 List: any types, flexible. 🧮 `array.array`/NumPy array: single type, memory-efficient, fast numeric operations.
```python
import array
arr = array.array("i", [1, 2, 3])
```

### 1️⃣0️⃣9️⃣ Q109. Remove duplicates from a list?
```python
l = [1, 2, 2, 3]
print(list(set(l)))                 # unordered
print(list(dict.fromkeys(l)))       # keeps order
```

### 1️⃣1️⃣0️⃣ Q110. Second-largest element?
```python
l = [10, 40, 30, 40]
print(sorted(set(l))[-2])   # 30
```

---

## 🧱 Section 7: Tuple Data Structure (111–120)

### 1️⃣1️⃣1️⃣ Q111. What is a tuple?
💡 Ordered, **immutable** collection.
```python
t = (1, 2, 3)
```

### 1️⃣1️⃣2️⃣ Q112. Why are tuples immutable?
For safety, hashability, memory efficiency and faster access; ideal for fixed data (coordinates, DB records).

### 1️⃣1️⃣3️⃣ Q113. List vs tuple?
| 📋 List | 🧱 Tuple |
|---|---|
| Mutable | Immutable |
| `[]` | `()` |
| More methods | Fewer methods |
| Slower | Faster |
| Not hashable | Hashable (if items are) |

### 1️⃣1️⃣4️⃣ Q114. Single-element tuple?
```python
t = (5,)       # comma needed
print(type((5)), type(t))   # int tuple
```

### 1️⃣1️⃣5️⃣ Q115. Tuple packing?
```python
t = 1, 2, 3
```

### 1️⃣1️⃣6️⃣ Q116. Tuple unpacking?
```python
a, b, c = t
x, *y = (1, 2, 3)
```

### 1️⃣1️⃣7️⃣ Q117. Can a tuple contain mutable objects?
Yes (see Q40). The tuple's references are fixed, but the inner object can change.

### 1️⃣1️⃣8️⃣ Q118. Nested tuple?
```python
n = ((1, 2), (3, 4))
print(n[1][0])   # 3
```

### 1️⃣1️⃣9️⃣ Q119. Advantages of tuples over lists?
⚡ Faster, 💾 less memory, 🔐 safe from modification, 🗝️ usable as dict keys, good for returning multiple values.

### 1️⃣2️⃣0️⃣ Q120. `count()` and `index()`?
```python
t = (1, 2, 2, 3)
print(t.count(2), t.index(3))   # 2 3
```

---

## 🎯 Section 8: Set Data Structure (121–135)

### 1️⃣2️⃣1️⃣ Q121. What is a set?
💡 Unordered collection of **unique, hashable** elements.
```python
s = {1, 2, 3}; empty = set()   # {} makes a dict!
```

### 1️⃣2️⃣2️⃣ Q122. Features of a set?
✔️ Unique items · ✔️ Unordered · ✔️ Mutable · ✔️ Fast membership test O(1) · ❌ No indexing.

### 1️⃣2️⃣3️⃣ Q123. Why no duplicates?
Sets use hash tables; an equal element already present is not stored again.
```python
print({1, 1, 2})   # {1, 2}
```

### 1️⃣2️⃣4️⃣ Q124. Set vs list?
Set: unique, unordered, faster lookup. List: ordered, duplicates, indexable.

### 1️⃣2️⃣5️⃣ Q125. Set vs tuple?
Set: mutable, unique, unordered. Tuple: immutable, ordered, duplicates allowed.

### 1️⃣2️⃣6️⃣ Q126. What is frozenset?
🧊 An immutable, hashable set.
```python
f = frozenset([1, 2, 3])
```

### 1️⃣2️⃣7️⃣ Q127. `set` vs `frozenset`?
`set` can be modified (`add`, `remove`) and can't be a dict key; `frozenset` can't be changed but can be a dict key or set element.

### 1️⃣2️⃣8️⃣ Q128. Union, intersection, difference?
```python
a, b = {1, 2, 3}, {3, 4}
print(a | b, a & b, a - b)   # {1,2,3,4} {3} {1,2}
```

### 1️⃣2️⃣9️⃣ Q129. Symmetric difference?
Elements in either set but not both.
```python
print({1, 2, 3} ^ {3, 4})   # {1, 2, 4}
```

### 1️⃣3️⃣0️⃣ Q130. `remove()` vs `discard()`?
`remove` raises `KeyError` if missing; `discard` silently ignores.
```python
s = {1}; s.discard(5)
```

### 1️⃣3️⃣1️⃣ Q131. `pop()` in sets?
Removes and returns an **arbitrary** element.
```python
s = {10, 20}; print(s.pop())
```

### 1️⃣3️⃣2️⃣ Q132. Subset and superset?
```python
a, b = {1, 2}, {1, 2, 3}
print(a <= b, b >= a, a.issubset(b), b.issuperset(a))
```

### 1️⃣3️⃣3️⃣ Q133. `isdisjoint()`?
True if there are no common elements.
```python
print({1, 2}.isdisjoint({3, 4}))   # True
```

### 1️⃣3️⃣4️⃣ Q134. Can we store a list in a set?
❌ No — lists are unhashable (`TypeError`). Use a tuple instead.
```python
s = {(1, 2)}   # OK
```

### 1️⃣3️⃣5️⃣ Q135. Remove duplicates using a set?
```python
print(list(set([1, 1, 2, 3, 3])))
```

---

## 🗂️ Section 9: Dictionary Data Structure (136–150)

### 1️⃣3️⃣6️⃣ Q136. What is a dictionary?
💡 Collection of key–value pairs (ordered by insertion since Python 3.7).
```python
d = {"name": "Ali", "age": 22}
```

### 1️⃣3️⃣7️⃣ Q137. Features?
✔️ Key–value · ✔️ Mutable · ✔️ Unique keys · ✔️ Fast lookup O(1) avg · ✔️ Insertion-ordered.

### 1️⃣3️⃣8️⃣ Q138. Internal implementation?
🧠 Hash table with open addressing; keys are hashed to find a slot. Python 3.6+ uses a compact layout (indices array + entries array) that preserves insertion order.

### 1️⃣3️⃣9️⃣ Q139. Keys and values?
```python
d = {"a": 1}
print(list(d.keys()), list(d.values()))
```

### 1️⃣4️⃣0️⃣ Q140. Why must keys be hashable?
The hash determines the storage slot; mutable objects could change hash and become unfindable.
```python
# d = {[1,2]: "x"}  → TypeError: unhashable type: 'list'
d = {(1, 2): "ok"}
```

### 1️⃣4️⃣1️⃣ Q141. Duplicate keys?
❌ No. A repeated key overwrites the previous value.
```python
print({"a": 1, "a": 2})   # {'a': 2}
```

### 1️⃣4️⃣2️⃣ Q142. Duplicate values?
✅ Yes.
```python
d = {"a": 1, "b": 1}
```

### 1️⃣4️⃣3️⃣ Q143. `get()` vs direct access?
```python
d = {"a": 1}
print(d.get("z", 0))   # 0
# d["z"]               # KeyError
```

### 1️⃣4️⃣4️⃣ Q144. `update()` vs assignment?
`d[k] = v` sets one key. `update()` merges many keys at once.
```python
d = {"a": 1}; d.update({"b": 2, "a": 9}); print(d)
```

### 1️⃣4️⃣5️⃣ Q145. `keys()`, `values()`, `items()`?
```python
d = {"x": 1, "y": 2}
for k, v in d.items(): print(k, v)
```

### 1️⃣4️⃣6️⃣ Q146. Dictionary comprehension?
```python
sq = {x: x**2 for x in range(4)}
```

### 1️⃣4️⃣7️⃣ Q147. Nested dictionary?
```python
students = {"s1": {"name": "A", "marks": 90}}
print(students["s1"]["marks"])
```

### 1️⃣4️⃣8️⃣ Q148. `pop()` vs `popitem()`?
`pop(key)` removes a specific key; `popitem()` removes the **last inserted** pair (LIFO).
```python
d = {"a": 1, "b": 2}
d.pop("a"); print(d.popitem())   # ('b', 2)
```

### 1️⃣4️⃣9️⃣ Q149. `setdefault()`?
Returns the value if key exists; otherwise inserts the default and returns it.
```python
d = {}
d.setdefault("x", []).append(1)
```

### 1️⃣5️⃣0️⃣ Q150. Dictionary unpacking with `**`?
```python
a = {"x": 1}; b = {"y": 2}
merged = {**a, **b}
def f(x, y): return x + y
print(f(**merged))   # 3
```

---

# 🟡 PART 2: INTERMEDIATE LEVEL (Questions 151–350)

## 🧩 Section 10: Functions (151–175)

### 🔹 Q151. What is a function?
💡 A reusable named block of code that performs a task.
```python
def greet(name):
    return f"Hello {name}"
```

### 🔹 Q152. Advantages of functions?
♻️ Reusability · 🧹 Cleaner code · 🧪 Easy testing · 🛠️ Easy maintenance · 🧩 Modularity.

### 🔹 Q153. Define and call a function?
```python
def add(a, b):      # define
    return a + b
print(add(2, 3))    # call → 5
```

### 🔹 Q154. Built-in vs user-defined?
Built-in: ready-made (`len`, `print`, `sum`). User-defined: created with `def` by you.

### 🔹 Q155. Parameters vs arguments?
**Parameter** = variable in the definition; **argument** = actual value passed.
```python
def f(x): ...   # x = parameter
f(10)           # 10 = argument
```

### 🔹 Q156. Positional vs keyword arguments?
```python
def info(name, age): print(name, age)
info("Ali", 20)              # positional
info(age=20, name="Ali")     # keyword
```

### 🔹 Q157. Default arguments?
```python
def power(x, n=2): return x ** n
print(power(3), power(3, 3))   # 9 27
```
⚠️ Never use mutable defaults like `def f(a=[])` — the list is shared across calls.

### 🔹 Q158. Variable-length arguments?
Allow any number of arguments using `*args` and `**kwargs`.

### 🔹 Q159. `*args`?
Collects extra positional arguments into a **tuple**.
```python
def total(*args): return sum(args)
print(total(1, 2, 3))   # 6
```

### 🔹 Q160. `**kwargs`?
Collects extra keyword arguments into a **dict**.
```python
def show(**kw): print(kw)
show(a=1, b=2)   # {'a': 1, 'b': 2}
```

### 🔹 Q161. `*args` vs `**kwargs`?
`*args` → tuple of positional values; `**kwargs` → dict of named values. Order in signature: `def f(a, *args, k=1, **kwargs)`.

### 🔹 Q162. Keyword-only argument?
Arguments after `*` must be passed by name.
```python
def f(a, *, b): return a + b
f(1, b=2)
```

### 🔹 Q163. Positional-only argument? (3.8+)
Arguments before `/` can't be passed by name.
```python
def f(a, b, /): return a + b
f(1, 2)   # f(a=1, b=2) → TypeError
```

### 🔹 Q164. Argument unpacking?
```python
def add(a, b, c): return a + b + c
print(add(*[1, 2, 3]))
print(add(**{"a": 1, "b": 2, "c": 3}))
```

### 🔹 Q165. `return` statement?
Exits the function and sends a value back to the caller.
```python
def sq(x): return x * x
```

### 🔹 Q166. Function with no return?
It returns `None`.
```python
def f(): pass
print(f())   # None
```

### 🔹 Q167. `return` vs `print()`?
`return` gives a value back to code (usable later); `print` only displays text.
```python
def a(): return 5
def b(): print(5)
x = a(); y = b()   # y is None
```

### 🔹 Q168. Return multiple values?
Yes — as a tuple.
```python
def stats(l): return min(l), max(l)
lo, hi = stats([3, 1, 9])
```

### 🔹 Q169. Lambda function?
Small anonymous one-expression function.
```python
sq = lambda x: x * x
print(sq(4))   # 16
```

### 🔹 Q170. Anonymous functions?
Functions without a name — created with `lambda`, typically passed inline.
```python
print(sorted(["bb", "a"], key=lambda s: len(s)))
```

### 🔹 Q171. Higher-order function?
A function that takes functions as arguments or returns one (`map`, `filter`, `sorted`).
```python
def apply(f, x): return f(x)
print(apply(str.upper, "hi"))
```

### 🔹 Q172. Callback function?
A function passed to another to be called later.
```python
def run(cb): cb("done")
run(print)
```

### 🔹 Q173. Function composition?
Combining functions so the output of one feeds the next.
```python
compose = lambda f, g: lambda x: f(g(x))
inc_then_double = compose(lambda x: x * 2, lambda x: x + 1)
print(inc_then_double(3))   # 8
```

### 🔹 Q174. Function vs method?
A **function** is standalone; a **method** is defined in a class and bound to an object.
```python
len("abc")        # function
"abc".upper()    # method
```

### 🔹 Q175. First-class function?
Functions are objects: assignable, passable, returnable, storable.
```python
f = print; f("works")
ops = {"add": lambda a, b: a + b}
```

---

## 🔭 Section 11: Scope and Namespace (176–190)

### 🔹 Q176. What is a namespace?
🗺️ A mapping of names to objects (like a dict). E.g. `globals()` returns the global namespace.

### 🔹 Q177. Types of namespaces?
Built-in · Global (module) · Enclosing · Local (function) — plus class namespaces.

### 🔹 Q178. LEGB rule?
Lookup order: **L**ocal → **E**nclosing → **G**lobal → **B**uilt-in.
```python
x = "global"
def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print(x)      # local
    inner()
outer()
```

### 🔹 Q179. Local scope?
Names created inside a function; exist only during the call.

### 🔹 Q180. Global scope?
Names defined at module level; visible throughout the module.

### 🔹 Q181. Enclosing scope?
Variables of an outer function visible to the inner function.

### 🔹 Q182. Built-in scope?
Names pre-loaded by Python (`len`, `print`, `range`, `Exception`) from the `builtins` module.

### 🔹 Q183. `global` keyword?
```python
count = 0
def inc():
    global count
    count += 1
inc(); print(count)   # 1
```

### 🔹 Q184. `nonlocal` keyword?
```python
def outer():
    n = 0
    def inc():
        nonlocal n
        n += 1
    inc(); return n
print(outer())   # 1
```

### 🔹 Q185. `global` vs `nonlocal`?
`global` → module-level variable; `nonlocal` → nearest enclosing function variable (not global).

### 🔹 Q186. Variable shadowing?
A local name hides an outer name with the same identifier.
```python
x = 1
def f():
    x = 2    # shadows global x
```
⚠️ Shadowing built-ins like `list = [1]` breaks `list()` later.

### 🔹 Q187. Name resolution?
The process Python uses to find what a name refers to (LEGB search).

### 🔹 Q188. Closure?
An inner function that remembers variables from its enclosing scope even after the outer function finished.
```python
def multiplier(n):
    def m(x): return x * n
    return m
double = multiplier(2)
print(double(5))   # 10
```

### 🔹 Q189. Nested function?
A function defined inside another.
```python
def outer():
    def inner(): return "hi"
    return inner()
```

### 🔹 Q190. Can inner access outer variables?
✅ Yes for reading; use `nonlocal` to modify.

---

## 🪞 Section 12: Recursion (191–205)

### 🔹 Q191. What is recursion?
A function calling itself to solve smaller sub-problems.
```python
def fact(n): return 1 if n <= 1 else n * fact(n - 1)
```

### 🔹 Q192. How does recursion work internally?
Each call pushes a **stack frame** (args, locals, return address) onto the call stack; frames pop as calls return.

### 🔹 Q193. Base condition?
The stopping case that returns without recursing (`n <= 1`).

### 🔹 Q194. Recursive condition?
The part that calls the function with a smaller input (`n * fact(n-1)`).

### 🔹 Q195. Recursion depth limit?
Default ≈ 1000 frames.
```python
import sys; print(sys.getrecursionlimit())
```

### 🔹 Q196. Recursion vs iteration?
Recursion: elegant, uses call stack, risk of overflow. Iteration: loops, constant memory, usually faster.

### 🔹 Q197. Direct recursion?
A function calls itself directly (`fact` above).

### 🔹 Q198. Indirect recursion?
`A` calls `B`, `B` calls `A`.

### 🔹 Q199. Tail recursion?
The recursive call is the **last** operation.
```python
def fact(n, acc=1):
    return acc if n <= 1 else fact(n - 1, acc * n)
```

### 🔹 Q200. Does Python optimize tail recursion?
❌ No (Guido rejected it to keep readable stack traces). Convert to loops when depth is large.

### 🔹 Q201. Mutual recursion?
```python
def is_even(n): return True if n == 0 else is_odd(n - 1)
def is_odd(n):  return False if n == 0 else is_even(n - 1)
print(is_even(10))
```

### 🔹 Q202. Stack overflow in recursion?
Missing base case or too deep → `RecursionError: maximum recursion depth exceeded`.
```python
def bad(): bad()
# bad() → RecursionError
```

### 🔹 Q203. Increase recursion limit?
```python
import sys; sys.setrecursionlimit(5000)
```
⚠️ Too high may crash the interpreter.

### 🔹 Q204. Advantages and disadvantages?
✅ Clean for trees, graphs, divide & conquer. ❌ Memory heavy, slower, depth limit.

### 🔹 Q205. Recursion vs iteration — when to use?
Use recursion for naturally recursive structures (trees, DFS, permutations); use iteration for simple repetition and large counts.

---

## 🏛️ Section 13: OOP – Fundamentals (206–225)

### 🔹 Q206. What is OOP?
Programming paradigm organising code into **objects** (data + behaviour) based on classes.

### 🔹 Q207. Why use OOP?
Reusability, modularity, easier maintenance, real-world modelling, security through encapsulation.

### 🔹 Q208. Main principles?
🔒 Encapsulation · 🧬 Inheritance · 🎭 Polymorphism · 🎨 Abstraction.

### 🔹 Q209. What is a class?
Blueprint for creating objects.
```python
class Car:
    pass
```

### 🔹 Q210. What is an object?
An instance of a class.
```python
c = Car()
```

### 🔹 Q211. Class vs object?
Class = design/blueprint (no memory for data until instantiated). Object = real thing created from it.

### 🔹 Q212. Attribute?
A variable belonging to a class/object (`self.color`).

### 🔹 Q213. Method?
A function defined inside a class.

### 🔹 Q214. Instance attribute?
Unique per object, defined in `__init__` via `self`.

### 🔹 Q215. Class attribute?
Shared across all instances, defined in class body.
```python
class Car:
    wheels = 4              # class attribute
    def __init__(self, c):
        self.color = c      # instance attribute
```

### 🔹 Q216. Instance vs class attributes?
```python
a, b = Car("red"), Car("blue")
Car.wheels = 6
print(a.wheels, b.wheels, a.color, b.color)   # 6 6 red blue
```

### 🔹 Q217. `self` parameter?
Reference to the current instance; first parameter of instance methods.

### 🔹 Q218. Why is `self` used?
So methods know which object's data to access/modify. `obj.m()` becomes `Class.m(obj)`.

### 🔹 Q219. Is `self` a keyword?
❌ No — only a strong convention. Any name works, but don't change it.

### 🔹 Q220. `__init__()` method?
Initializer called automatically after object creation to set attributes.
```python
class P:
    def __init__(self, n): self.n = n
```

### 🔹 Q221. What is a constructor?
In OOP, a special method that creates/initializes objects. In Python this role is split between `__new__` and `__init__`.

### 🔹 Q222. Is `__init__` actually a constructor?
Technically it's an **initializer**; the real constructor (creator) is `__new__`, which allocates the object.

### 🔹 Q223. `__new__()` vs `__init__()`?
```python
class A:
    def __new__(cls):
        print("new"); return super().__new__(cls)
    def __init__(self): print("init")
A()   # new → init
```
`__new__` creates and returns the instance; `__init__` initialises it.

### 🔹 Q224. Instance method?
Method that takes `self` and works with instance data.

### 🔹 Q225. Multiple objects from one class?
```python
c1 = Car("red"); c2 = Car("green")
cars = [Car(c) for c in ["a", "b", "c"]]
```

---

## 🏗️ Section 14: OOP – Four Pillars (226–255)

### 🔒 Encapsulation

### 🔹 Q226. What is encapsulation?
Bundling data and methods together and restricting direct access to internals.

### 🔹 Q227. Why important?
Data protection, validation, loose coupling, easier changes.

### 🔹 Q228. Public, protected, private?
```python
class A:
    def __init__(self):
        self.pub = 1       # public
        self._prot = 2     # protected (convention)
        self.__priv = 3    # private (name mangled)
```

### 🔹 Q229. Name mangling?
`__priv` is renamed to `_ClassName__priv` to avoid accidental override/access.

### 🔹 Q230. Access private attributes?
```python
a = A()
print(a._A__priv)   # 3 (possible but discouraged)
```

### 🔹 Q231. Getter and setter methods?
Control reading/writing attributes with validation.
```python
class Acc:
    def __init__(self): self.__bal = 0
    def get_bal(self): return self.__bal
    def set_bal(self, v):
        if v >= 0: self.__bal = v
```

### 🔹 Q232. `@property` decorator?
Pythonic getter/setter.
```python
class Acc:
    def __init__(self): self._b = 0
    @property
    def balance(self): return self._b
    @balance.setter
    def balance(self, v):
        if v < 0: raise ValueError("negative")
        self._b = v
a = Acc(); a.balance = 50; print(a.balance)
```

### 🧬 Inheritance

### 🔹 Q233. What is inheritance?
A child class acquires attributes/methods from a parent class.
```python
class Animal:
    def speak(self): print("sound")
class Dog(Animal): pass
Dog().speak()
```

### 🔹 Q234. Advantages?
Code reuse, extensibility, logical hierarchy, polymorphism support.

### 🔹 Q235. Types of inheritance?
Single, Multiple, Multilevel, Hierarchical, Hybrid.

### 🔹 Q236. Single?
```python
class A: pass
class B(A): pass
```

### 🔹 Q237. Multiple?
```python
class A: pass
class B: pass
class C(A, B): pass
```

### 🔹 Q238. Multilevel?
```python
class A: pass
class B(A): pass
class C(B): pass
```

### 🔹 Q239. Hierarchical?
```python
class A: pass
class B(A): pass
class C(A): pass
```

### 🔹 Q240. Hybrid?
Combination of types (e.g. diamond: `D(B, C)` where `B, C` inherit `A`).

### 🎭 Polymorphism

### 🔹 Q241. What is polymorphism?
"Many forms" — same interface, different behaviour.
```python
print(len("abc"), len([1, 2]))
```

### 🔹 Q242. Types of polymorphism?
Compile-time style (overloading — limited in Python) and run-time (overriding); also duck typing and operator overloading.

### 🔹 Q243. Method overriding?
```python
class Bird:
    def fly(self): print("flies")
class Penguin(Bird):
    def fly(self): print("can't fly")
Penguin().fly()
```

### 🔹 Q244. Method overloading?
Same method name with different parameters.

### 🔹 Q245. Does Python support it directly?
❌ No — the latest definition replaces earlier ones.
```python
class A:
    def f(self, a): ...
    def f(self, a, b): ...   # overwrites previous
```

### 🔹 Q246. Overloading-like behaviour?
```python
class Calc:
    def add(self, *args): return sum(args)
    def area(self, a, b=None): return a*a if b is None else a*b
# or use functools.singledispatchmethod
```

### 🔹 Q247. Operator overloading?
Defining how operators work for custom classes via magic methods.
```python
class V:
    def __init__(self, x): self.x = x
    def __add__(self, o): return V(self.x + o.x)
print((V(1) + V(2)).x)   # 3
```

### 🔹 Q248. Duck typing?
"If it walks like a duck…" — behaviour matters, not type.
```python
class Duck:  
    def speak(self): print("Quack")
class Dog:   
    def speak(self): print("Woof")
for a in (Duck(), Dog()): a.speak()
```

### 🎨 Abstraction

### 🔹 Q249. What is abstraction?
Hiding implementation details and exposing only essential features.

### 🔹 Q250. Why use abstraction?
Reduces complexity, enforces a contract, improves maintainability.

### 🔹 Q251. Abstract class?
A class that cannot be instantiated and may contain abstract methods.

### 🔹 Q252. Abstract method?
A method declared but not implemented; subclasses must implement it.

### 🔹 Q253. `abc` module?
Abstract Base Classes module providing `ABC` and `abstractmethod`.

### 🔹 Q254. `ABC` class?
```python
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): ...
class Sq(Shape):
    def __init__(self, s): self.s = s
    def area(self): return self.s ** 2
print(Sq(3).area())
# Shape() → TypeError
```

### 🔹 Q255. Abstraction vs encapsulation?
Abstraction = **what** it does (design level, hide complexity). Encapsulation = **how** data is protected (implementation level, restrict access).

---

## 🚀 Section 15: OOP – Advanced Concepts (256–280)

### 🔹 Q256. Instance, class and static methods?
```python
class A:
    c = 0
    def inst(self): return "instance"
    @classmethod
    def cls_m(cls): return cls.c
    @staticmethod
    def stat(x): return x * 2
```
Instance → uses `self`; class → uses `cls`; static → uses neither.

### 🔹 Q257. `@classmethod`?
Receives the class as first argument; used for alternative constructors.
```python
class P:
    def __init__(self, n): self.n = n
    @classmethod
    def from_str(cls, s): return cls(s.title())
print(P.from_str("ali").n)
```

### 🔹 Q258. `@staticmethod`?
Utility function inside a class namespace; no access to `self`/`cls`.
```python
class M:
    @staticmethod
    def add(a, b): return a + b
```

### 🔹 Q259. classmethod vs staticmethod?
classmethod can access/modify class state and works with inheritance (`cls`); staticmethod is just a namespaced function.

### 🔹 Q260. MRO?
Order in which Python searches base classes (C3 linearization).
```python
class A: pass
class B(A): pass
class C(A): pass
class D(B, C): pass
print([k.__name__ for k in D.mro()])   # D B C A object
```

### 🔹 Q261. `super()`?
Returns a proxy to call parent-class methods.
```python
class A:
    def hi(self): print("A")
class B(A):
    def hi(self):
        super().hi(); print("B")
B().hi()
```

### 🔹 Q262. `super()` in multiple inheritance?
It follows the **MRO**, not just the direct parent, so each class in the chain is called once.

### 🔹 Q263. Diamond problem?
Ambiguity when a class inherits from two classes that share a common base — which parent's method wins?

### 🔹 Q264. How does Python solve it?
C3 linearization gives a consistent MRO: `D → B → C → A`.

### 🔹 Q265. Cooperative multiple inheritance?
Every class uses `super()` so all parents' methods get called in MRO order.
```python
class A:
    def f(self): print("A")
class B(A):
    def f(self): print("B"); super().f()
class C(A):
    def f(self): print("C"); super().f()
class D(B, C):
    def f(self): print("D"); super().f()
D().f()   # D B C A
```

### 🔹 Q266. Composition?
Building a class from other objects ("has-a"); parts cannot exist independently.
```python
class Engine: pass
class Car:
    def __init__(self): self.engine = Engine()
```

### 🔹 Q267. Aggregation?
"Has-a" but the part can exist independently.
```python
class Teacher: pass
class Dept:
    def __init__(self, t): self.t = t   # teacher passed in
```

### 🔹 Q268. Inheritance vs composition?
Inheritance = "is-a" (tight coupling). Composition = "has-a" (flexible). Prefer composition when possible.

### 🔹 Q269. Association?
A general relationship where objects use each other (Doctor ↔ Patient) without ownership.

### 🔹 Q270. Aggregation vs composition?
Aggregation: weak ownership (Library–Book can exist separately). Composition: strong ownership (House–Room dies with house).

### 🔹 Q271. Is-a relationship?
Inheritance: `Dog` **is an** `Animal`.

### 🔹 Q272. Has-a relationship?
Composition/aggregation: `Car` **has an** `Engine`.

### 🔹 Q273. Magic methods?
Special methods with double underscores that Python calls implicitly (`__init__`, `__add__`, `__len__`).

### 🔹 Q274. Dunder methods?
Same thing — "double underscore" methods.

### 🔹 Q275. `__str__()`?
Readable string for end users (`print`, `str()`).

### 🔹 Q276. `__repr__()`?
Unambiguous developer representation (ideally `eval`-able).
```python
class P:
    def __init__(self, n): self.n = n
    def __str__(self): return f"Person {self.n}"
    def __repr__(self): return f"P({self.n!r})"
p = P("Ali"); print(p); print(repr(p))
```

### 🔹 Q277. `__str__` vs `__repr__`?
`__str__` → user-friendly; `__repr__` → debugging; if `__str__` is missing, `print` falls back to `__repr__`.

### 🔹 Q278. `__del__()` and destructors?
Called when an object is about to be destroyed (refcount 0). Timing isn't guaranteed; prefer context managers.
```python
class T:
    def __del__(self): print("destroyed")
t = T(); del t
```

### 🔹 Q279. Object identity?
Unique ID of an object (`id(obj)`), checked using `is`.

### 🔹 Q280. Equality vs identity?
`==` calls `__eq__` (same value); `is` checks same object.
```python
class P:
    def __init__(s, v): s.v = v
    def __eq__(s, o): return s.v == o.v
print(P(1) == P(1), P(1) is P(1))   # True False
```

---

## 🚨 Section 16: Exception Handling (281–300)

### 🔹 Q281. What is an exception?
An event raised at runtime that disrupts normal flow (`ValueError`, `ZeroDivisionError`).

### 🔹 Q282. Exception handling?
Catching and managing exceptions with `try/except` so the program doesn't crash.

### 🔹 Q283. Why important?
Graceful failure, user-friendly messages, resource cleanup, robust programs.

### 🔹 Q284. Error vs exception?
Syntax errors occur before running and can't be caught; exceptions occur at runtime and can be handled.

### 🔹 Q285. `try` block?
Contains code that may raise an exception.

### 🔹 Q286. `except` block?
Handles the exception.
```python
try:
    int("abc")
except ValueError:
    print("Invalid number")
```

### 🔹 Q287. `else` block?
Runs only if **no** exception occurred.
```python
try: x = 5 / 1
except ZeroDivisionError: print("err")
else: print("success")
```

### 🔹 Q288. `finally` block?
Always runs (cleanup: close files/connections).
```python
try: pass
finally: print("always")
```

### 🔹 Q289. `finally` vs `else`?
`else` runs only on success; `finally` runs regardless.

### 🔹 Q290. Multiple exceptions?
```python
try:
    int("x")
except (ValueError, TypeError) as e:
    print(e)
except Exception:
    print("other")
```

### 🔹 Q291. Exception chaining?
Linking exceptions with `raise ... from ...`.
```python
try:
    int("x")
except ValueError as e:
    raise RuntimeError("Parsing failed") from e
```

### 🔹 Q292. `raise` keyword?
```python
def age(a):
    if a < 0: raise ValueError("Age can't be negative")
```

### 🔹 Q293. `raise` vs `assert`?
`raise` throws any exception deliberately; `assert cond, msg` is a debugging check raising `AssertionError` (disabled with `python -O`).
```python
assert 1 + 1 == 2, "math broke"
```

### 🔹 Q294. Custom exception?
```python
class InvalidAgeError(Exception):
    pass
raise InvalidAgeError("Bad age")
```

### 🔹 Q295. Exception propagation?
An unhandled exception moves up the call stack until caught or the program terminates.

### 🔹 Q296. Exception hierarchy?
`BaseException → Exception → (ArithmeticError → ZeroDivisionError, LookupError → KeyError/IndexError, ValueError, TypeError, OSError …)`; also `SystemExit`, `KeyboardInterrupt`.

### 🔹 Q297. `BaseException`?
Root of all exceptions.

### 🔹 Q298. `Exception` vs `BaseException`?
`Exception` is for regular program errors; `BaseException` also includes system-exiting ones (`SystemExit`, `KeyboardInterrupt`, `GeneratorExit`) that you normally shouldn't catch.

### 🔹 Q299. `try-except-finally`?
```python
try:
    f = open("a.txt")
except FileNotFoundError:
    print("missing")
finally:
    print("done")
```

### 🔹 Q300. Nested try-except?
✅ Yes.
```python
try:
    try: 1 / 0
    except ZeroDivisionError: raise ValueError("inner")
except ValueError as e: print(e)
```

---

## 📁 Section 17: File Handling (301–315)

### 🔹 Q301. What is file handling?
Reading from and writing to files on disk.

### 🔹 Q302. File modes?
`r` read, `w` write (truncate), `a` append, `x` exclusive create, `b` binary, `t` text, `+` read/write.

### 🔹 Q303. `r`, `w`, `a`, `x`?
```python
open("f.txt", "w").write("hi")   # overwrites/creates
open("f.txt", "a").write("!")    # appends
# open("f.txt","x") → FileExistsError if exists
```

### 🔹 Q304. Text vs binary files?
Text: human-readable characters (`.txt`, `.csv`). Binary: bytes (`.jpg`, `.pdf`), opened with `"rb"/"wb"`.

### 🔹 Q305. `open()`?
```python
f = open("data.txt", "r", encoding="utf-8")
```

### 🔹 Q306. `close()`?
Releases the file handle and flushes buffers.
```python
f.close()
```

### 🔹 Q307. `read()`?
```python
with open("data.txt") as f:
    print(f.read())      # whole file
```

### 🔹 Q308. `read()` vs `readline()` vs `readlines()`?
```python
f.read()       # entire content as str
f.readline()   # one line
f.readlines()  # list of all lines
```

### 🔹 Q309. `write()` and `writelines()`?
```python
with open("o.txt", "w") as f:
    f.write("Hello\n")
    f.writelines(["a\n", "b\n"])
```

### 🔹 Q310. File cursor?
The current position in the file where the next read/write happens.

### 🔹 Q311. `seek()` vs `tell()`?
```python
with open("data.txt") as f:
    f.read(5)
    print(f.tell())   # 5
    f.seek(0)         # go back to start
```

### 🔹 Q312. `with` statement?
Ensures resources are cleaned up automatically.

### 🔹 Q313. Context manager?
An object with `__enter__` and `__exit__` used with `with`.

### 🔹 Q314. Why use context managers for files?
Auto-close even on exceptions; no resource leaks; shorter code.

### 🔹 Q315. Handle file exceptions?
```python
try:
    with open("x.txt") as f:
        data = f.read()
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("No permission")
```

---

## 📦 Section 18: Modules and Packages (316–330)

### 🔹 Q316. Module?
A `.py` file containing definitions/code that can be imported.
```python
# mymod.py
def hi(): return "hi"
```

### 🔹 Q317. Package?
A directory of modules (with `__init__.py`, optional in 3.3+ namespace packages).

### 🔹 Q318. Module vs package?
Module = single file; package = folder of modules.

### 🔹 Q319. `import` statement?
```python
import math
print(math.sqrt(16))
```

### 🔹 Q320. `import module` vs `from module import`?
```python
import math              # math.pi
from math import pi      # pi directly
from math import *       # ⚠️ avoid: pollutes namespace
```

### 🔹 Q321. Alias?
```python
import numpy as np
```

### 🔹 Q322. Use of `as`?
Gives a shorter/different name: `from datetime import datetime as dt`.

### 🔹 Q323. `__init__.py`?
Marks a directory as a package, runs on import, can define `__all__` and expose a public API.

### 🔹 Q324. Module search path?
Order: current directory → `PYTHONPATH` → standard library → site-packages.

### 🔹 Q325. `sys.path`?
```python
import sys; print(sys.path)
sys.path.append("/my/folder")
```

### 🔹 Q326. Absolute vs relative imports?
```python
from mypkg.utils import f     # absolute
from .utils import f          # relative (same package)
from ..core import g          # parent package
```

### 🔹 Q327. Circular import?
Module A imports B while B imports A → ImportError/partially initialised module. Fix: restructure, import inside functions, or extract shared code.

### 🔹 Q328. `importlib`?
```python
import importlib
m = importlib.import_module("math")
importlib.reload(m)
```

### 🔹 Q329. Built-in vs user-defined module?
Built-in (`math`, `os`, `sys`) ship with Python; user-defined are your own `.py` files.

### 🔹 Q330. Create and import your own package?
```
shop/
├── __init__.py
└── billing.py     # def total(p): return p*1.18
```
```python
from shop.billing import total
print(total(100))
```

---

## ⚡ Section 19: Comprehensions & Functional Programming (331–340)

### 🔹 Q331. List comprehension?
```python
[x for x in range(10) if x % 2]
```

### 🔹 Q332. Dictionary comprehension?
```python
{c: ord(c) for c in "abc"}
```

### 🔹 Q333. Set comprehension?
```python
{x % 3 for x in range(10)}   # {0,1,2}
```

### 🔹 Q334. Generator expression?
```python
g = (x * x for x in range(5))
print(next(g))
```

### 🔹 Q335. List comp vs generator expression?
List comp builds everything in memory; generator expression is lazy and memory-efficient.
```python
import sys
print(sys.getsizeof([i for i in range(10**5)]), sys.getsizeof((i for i in range(10**5))))
```

### 🔹 Q336. `map()`?
```python
print(list(map(lambda x: x * 2, [1, 2, 3])))
```

### 🔹 Q337. `filter()`?
```python
print(list(filter(lambda x: x > 1, [1, 2, 3])))
```

### 🔹 Q338. `reduce()`?
```python
from functools import reduce
print(reduce(lambda a, b: a * b, [1, 2, 3, 4]))   # 24
```

### 🔹 Q339. `map` vs `filter` vs `reduce`?
`map` transforms each item; `filter` keeps items passing a test; `reduce` folds all items into one value.

### 🔹 Q340. `zip()`?
```python
print(list(zip([1, 2], ["a", "b"])))   # [(1,'a'),(2,'b')]
```

---

## 🔃 Section 20: Sorting and Iteration (341–350)

### 🔹 Q341. `sorted()` vs `sort()`?
See Q101: `sorted()` returns new list; `sort()` mutates the list.

### 🔹 Q342. `key` parameter?
Function applied to each element to decide sort order.
```python
words = ["pear", "fig", "banana"]
print(sorted(words, key=len))
```

### 🔹 Q343. Stable sorting?
Equal elements keep their original relative order.
```python
data = [("a", 1), ("b", 1), ("c", 0)]
print(sorted(data, key=lambda x: x[1]))   # a before b
```

### 🔹 Q344. Which algorithm?
**Timsort** (hybrid merge + insertion sort): O(n log n) worst case, O(n) on nearly sorted data.

### 🔹 Q345. Iterable?
An object you can loop over (has `__iter__` or `__getitem__`): list, str, dict, file.

### 🔹 Q346. Iterator?
An object with `__iter__()` and `__next__()` that produces items one by one.

### 🔹 Q347. Iterable vs iterator?
```python
l = [1, 2]        # iterable
it = iter(l)      # iterator
print(next(it))   # 1
```
Iterables can be reused; iterators are exhausted once.

### 🔹 Q348. `iter()`?
Returns an iterator from an iterable. `iter(callable, sentinel)` also exists.

### 🔹 Q349. `next()`?
Fetches next item; accepts a default.
```python
it = iter([1]); print(next(it), next(it, "end"))
```

### 🔹 Q350. `StopIteration`?
Raised when an iterator has no more items; `for` loops catch it silently.

---

# 🔴 PART 3: ADVANCED LEVEL (Questions 351–500)

## 🔄 Section 21: Iterators and Generators (351–365)

### 🔸 Q351. Iterator protocol?
An object must implement `__iter__()` (returns itself) and `__next__()` (returns next value or raises `StopIteration`).

### 🔸 Q352. `__iter__()` and `__next__()`?
`__iter__` returns the iterator object; `__next__` returns the next element.

### 🔸 Q353. Custom iterator class?
```python
class Countdown:
    def __init__(self, n): self.n = n
    def __iter__(self): return self
    def __next__(self):
        if self.n <= 0: raise StopIteration
        self.n -= 1
        return self.n + 1
print(list(Countdown(3)))   # [3, 2, 1]
```

### 🔸 Q354. Generator?
A function using `yield` that produces values lazily.
```python
def gen():
    yield 1; yield 2
```

### 🔸 Q355. `yield`?
Pauses the function, returns a value, and keeps its state for resuming.

### 🔸 Q356. `return` vs `yield`?
`return` ends the function; `yield` suspends it so it can continue later.

### 🔸 Q357. What happens when a generator is called?
The body doesn't run; a generator object is returned. Code runs on each `next()` until the next `yield`.

### 🔸 Q358. Generator object?
```python
g = gen(); print(type(g))   # <class 'generator'>
```

### 🔸 Q359. Lazy evaluation?
Values are computed only when needed — saves memory and time.

### 🔸 Q360. Generator vs iterator?
Every generator is an iterator; generators are simpler to write (no class needed).

### 🔸 Q361. Generator function vs normal function?
Normal: runs fully and returns once. Generator: yields many values, retains local state.

### 🔸 Q362. `yield from`?
Delegates to a sub-iterator.
```python
def chain(a, b):
    yield from a
    yield from b
print(list(chain([1, 2], [3])))
```

### 🔸 Q363. `send()`?
Sends a value into the generator (becomes result of `yield`).
```python
def echo():
    while True:
        x = yield
        print("got", x)
e = echo(); next(e); e.send("hi")
```

### 🔸 Q364. `throw()` and `close()`?
`throw(exc)` raises an exception at the paused `yield`; `close()` raises `GeneratorExit` to stop it.
```python
g = gen(); next(g); g.close()
```

### 🔸 Q365. Advantages and disadvantages?
✅ Memory efficient, lazy, handles infinite streams. ❌ One-pass only, no random access, harder to debug.

---

## 🎀 Section 22: Decorators (366–380)

### 🔸 Q366. What is a decorator?
A function that wraps another function to add behaviour without modifying its code.

### 🔸 Q367. Why use decorators?
Logging, timing, authentication, caching, validation — reuse cross-cutting logic (DRY).

### 🔸 Q368. How do they work internally?
```python
@deco
def f(): ...
# is exactly:  f = deco(f)
```

### 🔸 Q369. Function decorator?
```python
def shout(fn):
    def wrapper(*a, **k):
        return fn(*a, **k).upper()
    return wrapper
@shout
def hi(): return "hello"
print(hi())   # HELLO
```

### 🔸 Q370. Nested function decorator?
The decorator contains an inner `wrapper` function (closure) as shown above.

### 🔸 Q371. Decorator with arguments?
```python
def repeat(n):
    def deco(fn):
        def wrapper(*a, **k):
            for _ in range(n): fn(*a, **k)
        return wrapper
    return deco
@repeat(3)
def hello(): print("hi")
hello()
```

### 🔸 Q372. Decorator with multiple functions?
One decorator can be applied to many functions.
```python
@shout
def a(): return "a"
@shout
def b(): return "b"
```

### 🔸 Q373. `functools.wraps()`?
Preserves original function metadata (`__name__`, `__doc__`).
```python
from functools import wraps
def deco(fn):
    @wraps(fn)
    def w(*a, **k): return fn(*a, **k)
    return w
```

### 🔸 Q374. Class decorator?
```python
def add_hello(cls):
    cls.hello = lambda self: "hello"
    return cls
@add_hello
class A: pass
print(A().hello())
```

### 🔸 Q375. Multiple decorators on one function?
✅ Yes.
```python
@deco1
@deco2
def f(): ...
```

### 🔸 Q376. Decorator chaining?
Applied bottom-up: `f = deco1(deco2(f))`.

### 🔸 Q377. Decorator vs closure?
A closure is a function remembering outer variables; a decorator is a pattern (usually implemented with closures) that wraps functions.

### 🔸 Q378. Built-in decorators?
`@property`, `@classmethod`, `@staticmethod`, `@functools.wraps`, `@functools.lru_cache`, `@dataclass`, `@abstractmethod`.

### 🔸 Q379. How does `@property` work internally?
`property` is a **descriptor** class implementing `__get__`/`__set__`/`__delete__`, so attribute access calls your methods.

### 🔸 Q380. Timer decorator?
```python
import time
from functools import wraps
def timer(fn):
    @wraps(fn)
    def w(*a, **k):
        s = time.perf_counter()
        r = fn(*a, **k)
        print(f"{fn.__name__} took {time.perf_counter()-s:.4f}s ⏱️")
        return r
    return w
@timer
def work(): sum(range(10**6))
work()
```

---

## 🧙 Section 23: Advanced OOP and Magic Methods (381–395)

### 🔸 Q381. Object lifecycle?
Creation (`__new__`) → initialisation (`__init__`) → use → refcount 0 → `__del__` → memory freed.

### 🔸 Q382. Object creation process?
`Class()` → `type.__call__` → `__new__(cls)` returns instance → `__init__(self)` runs.

### 🔸 Q383. `__call__()` vs `__init__()`?
`__init__` sets up a new object; `__call__` makes an instance callable like a function.
```python
class Adder:
    def __init__(self, n): self.n = n
    def __call__(self, x): return x + self.n
print(Adder(5)(10))   # 15
```

### 🔸 Q384. `__getattr__()`?
Called only when normal attribute lookup fails.
```python
class A:
    def __getattr__(self, name): return f"no {name}"
print(A().foo)
```

### 🔸 Q385. `__getattribute__()`?
Called for **every** attribute access.

### 🔸 Q386. `__getattr__` vs `__getattribute__`?
`__getattribute__` always runs first; `__getattr__` is a fallback. Use `object.__getattribute__(self, n)` inside to avoid recursion.

### 🔸 Q387. `__setattr__()` and `__delattr__()`?
```python
class A:
    def __setattr__(self, k, v):
        print("set", k); super().__setattr__(k, v)
    def __delattr__(self, k):
        print("del", k); super().__delattr__(k)
```

### 🔸 Q388. `__slots__`?
Restricts attributes and removes per-instance `__dict__`.
```python
class P:
    __slots__ = ("x", "y")
```

### 🔸 Q389. Advantages and limitations?
✅ Less memory, faster access. ❌ No dynamic attributes, tricky with multiple inheritance, no `__dict__`/weakref unless declared.

### 🔸 Q390. Metaclass?
A "class of classes" — controls class creation.

### 🔸 Q391. Default metaclass?
`type`.
```python
print(type(int), type(type))
```

### 🔸 Q392. Classes and metaclasses?
Object ← instance of class ← instance of metaclass.

### 🔸 Q393. Dynamic class creation?
Creating classes at runtime.

### 🔸 Q394. `type()` for dynamic classes?
```python
Dog = type("Dog", (object,), {"sound": lambda self: "Woof"})
print(Dog().sound())
```

### 🔸 Q395. Metaclass vs class decorator?
Metaclass: hooks into creation, inherited by subclasses, more powerful/complex. Class decorator: modifies an already created class, simpler, not inherited automatically.
```python
class Meta(type):
    def __new__(m, name, b, ns):
        ns["tag"] = "meta"; return super().__new__(m, name, b, ns)
class A(metaclass=Meta): pass
print(A.tag)
```

---

## 🧠 Section 24: Memory Management & Garbage Collection (396–410)

### 🔸 Q396. How does memory management work?
Private heap managed by Python's memory manager (pymalloc arenas), reference counting + cyclic garbage collector.

### 🔸 Q397. Reference counting?
Each object tracks references; at zero it is freed.
```python
import sys
a = []; b = a
print(sys.getrefcount(a))
```

### 🔸 Q398. Garbage collection?
Automatic reclaiming of unused memory.

### 🔸 Q399. Python garbage collector?
Generational cyclic GC (generations 0, 1, 2) that finds unreachable cycles.

### 🔸 Q400. `gc` module?
```python
import gc
gc.collect(); print(gc.get_count()); gc.disable()
```

### 🔸 Q401. Reference cycle?
```python
a = []; a.append(a)   # contains itself
```

### 🔸 Q402. How are circular references handled?
The cyclic GC detects groups of objects only referencing each other and frees them.

### 🔸 Q403. Stack vs heap?
Stack: function frames/call info (fast, auto). Heap: where all Python objects live (managed by GC).

### 🔸 Q404. Object allocation?
Objects are allocated on the heap; small objects use pooled blocks; free lists reuse memory (ints, lists).

### 🔸 Q405. Memory optimisation?
`__slots__`, generators, `array`/NumPy, `del` unused data, interning, avoid large copies, weak references.

### 🔸 Q406. GIL?
Mutex ensuring only one thread executes Python bytecode at a time in CPython (simplifies memory management). Newer free-threaded builds (3.13+, experimental) can disable it.

### 🔸 Q407. `sys.getsizeof()`?
```python
import sys
print(sys.getsizeof(10), sys.getsizeof([1, 2, 3]))
```
Shallow size in bytes only.

### 🔸 Q408. Interning?
Reusing a single object for equal immutable values (small ints −5..256, some strings).
```python
a, b = 100, 100; print(a is b)   # True
```

### 🔸 Q409. String interning?
```python
import sys
a = sys.intern("hello world"); b = sys.intern("hello world")
print(a is b)   # True
```

### 🔸 Q410. Weak references?
References that don't increase refcount.
```python
import weakref
class A: pass
a = A(); r = weakref.ref(a)
del a; print(r())   # None
```

---

## 🧵 Section 25: Multithreading & Multiprocessing (411–425)

### 🔸 Q411. Concurrency?
Managing multiple tasks overlapping in time (not necessarily at once).

### 🔸 Q412. Parallelism?
Tasks truly running simultaneously on multiple CPU cores.

### 🔸 Q413. Concurrency vs parallelism?
Concurrency = dealing with many things at once; parallelism = doing many things at once.

### 🔸 Q414. Multithreading?
Multiple threads in one process sharing memory; best for **I/O-bound** tasks.

### 🔸 Q415. Multiprocessing?
Multiple processes with separate memory; best for **CPU-bound** tasks (bypasses GIL).

### 🔸 Q416. Multithreading vs multiprocessing?
| 🧵 Threads | ⚙️ Processes |
|---|---|
| Shared memory | Separate memory |
| Limited by GIL | True parallelism |
| Light | Heavier |

### 🔸 Q417. `threading` module?
```python
import threading, time
def work(n): time.sleep(1); print("done", n)
ts = [threading.Thread(target=work, args=(i,)) for i in range(3)]
[t.start() for t in ts]; [t.join() for t in ts]
```

### 🔸 Q418. `multiprocessing` module?
```python
from multiprocessing import Pool
def sq(x): return x * x
if __name__ == "__main__":
    with Pool(4) as p: print(p.map(sq, range(5)))
```

### 🔸 Q419. Thread?
Smallest unit of execution inside a process.

### 🔸 Q420. Process?
An independent running program instance with its own memory space.

### 🔸 Q421. Race condition?
Result depends on timing of threads accessing shared data.
```python
# counter += 1 from many threads without a lock can lose updates
```

### 🔸 Q422. Deadlock?
Two threads each wait for a lock held by the other — both block forever.

### 🔸 Q423. Thread lock?
Mechanism to allow only one thread into a critical section at a time.

### 🔸 Q424. `Lock` class?
```python
import threading
lock = threading.Lock(); counter = 0
def inc():
    global counter
    for _ in range(100000):
        with lock: counter += 1
```

### 🔸 Q425. Lock vs RLock?
`Lock` can't be re-acquired by the same thread (deadlock); `RLock` (re-entrant) can be acquired multiple times by the owner thread.

---

## 🛰️ Section 26: Advanced Python Concepts (426–440)

### 🔸 Q426. GIL in detail?
CPython's reference counting isn't thread-safe, so a global lock serialises bytecode execution. Threads switch every ~5 ms. I/O releases the GIL, so threads help I/O-bound work. For CPU-bound work use `multiprocessing`, NumPy (C code releases GIL) or free-threaded builds.

### 🔸 Q427. Sync vs async?
Synchronous: one task at a time, blocking. Asynchronous: tasks yield while waiting, so others run.

### 🔸 Q428. `async` and `await`?
```python
import asyncio
async def hi():
    await asyncio.sleep(1)
    return "done"
```

### 🔸 Q429. Coroutine?
A function defined with `async def`; calling it returns a coroutine object that must be awaited.

### 🔸 Q430. `asyncio`?
```python
async def job(n):
    await asyncio.sleep(1); return n
async def main():
    print(await asyncio.gather(job(1), job(2), job(3)))   # ~1s total
asyncio.run(main())
```

### 🔸 Q431. Event-driven programming?
Flow controlled by events (clicks, messages, I/O ready) handled via an event loop and callbacks.

### 🔸 Q432. Context switching?
Saving one task's state and restoring another's (between threads/processes/coroutines).

### 🔸 Q433. Monkey patching?
Modifying classes/modules at runtime.
```python
class A:
    def f(self): return 1
A.f = lambda self: 99
print(A().f())
```

### 🔸 Q434. Introspection?
Examining objects at runtime.
```python
print(type(5), dir("a")[:3], hasattr("a", "upper"))
```

### 🔸 Q435. Reflection?
Inspecting **and modifying** program structure/behaviour at runtime.
```python
setattr(A, "x", 10); print(getattr(A, "x"))
```

### 🔸 Q436. Introspection vs reflection?
Introspection = look; reflection = look + change.

### 🔸 Q437. Dynamic attribute creation?
```python
class A: pass
a = A(); a.name = "Ali"; setattr(a, "age", 20)
```

### 🔸 Q438. Dynamic method creation?
```python
import types
def hello(self): return "hi"
a.hello = types.MethodType(hello, a)
```

### 🔸 Q439. Serialization?
Converting objects to a storable/transmittable format (JSON, pickle).
```python
import json
s = json.dumps({"a": 1})
```

### 🔸 Q440. Deserialization?
```python
print(json.loads(s))
import pickle; pickle.loads(pickle.dumps([1, 2]))
```
⚠️ Never unpickle untrusted data.

---

## 🧰 Section 27: Standard Library & Core Utilities (441–455)

### 🔸 Q441. Standard Library?
Bundled modules (`os`, `sys`, `math`, `json`, `re`, `datetime`, `collections`, `itertools`…) — "batteries included" 🔋.

### 🔸 Q442. `collections` module?
Specialised containers: `Counter`, `defaultdict`, `OrderedDict`, `deque`, `namedtuple`, `ChainMap`.

### 🔸 Q443. `Counter`?
```python
from collections import Counter
print(Counter("banana").most_common(2))   # [('a',3),('n',2)]
```

### 🔸 Q444. `defaultdict`?
```python
from collections import defaultdict
d = defaultdict(list); d["a"].append(1)
```

### 🔸 Q445. `OrderedDict`?
Dict remembering insertion order with extra methods (`move_to_end`); equality is order-sensitive.
```python
from collections import OrderedDict
od = OrderedDict(a=1, b=2); od.move_to_end("a")
```

### 🔸 Q446. `deque`?
Double-ended queue with O(1) appends/pops at both ends.
```python
from collections import deque
q = deque([1, 2]); q.appendleft(0); q.pop()
```

### 🔸 Q447. `namedtuple`?
```python
from collections import namedtuple
P = namedtuple("P", "x y"); p = P(1, 2); print(p.x)
```

### 🔸 Q448. `itertools`?
Fast iterator building blocks (`count`, `cycle`, `chain`, `product`, `permutations`…).

### 🔸 Q449. `product()`?
```python
from itertools import product
print(list(product([1, 2], "ab")))
```

### 🔸 Q450. `permutations()`?
```python
from itertools import permutations
print(list(permutations([1, 2, 3], 2)))
```

### 🔸 Q451. `combinations()`?
```python
from itertools import combinations
print(list(combinations([1, 2, 3], 2)))   # (1,2),(1,3),(2,3)
```

### 🔸 Q452. `groupby()`?
Groups consecutive items (sort first).
```python
from itertools import groupby
for k, g in groupby("aaabbc"): print(k, len(list(g)))
```

### 🔸 Q453. `functools`?
Higher-order tools: `reduce`, `partial`, `lru_cache`, `wraps`, `cmp_to_key`, `singledispatch`.

### 🔸 Q454. `lru_cache()`?
Memoization.
```python
from functools import lru_cache
@lru_cache(maxsize=None)
def fib(n): return n if n < 2 else fib(n-1) + fib(n-2)
print(fib(50))
```

### 🔸 Q455. `operator` module?
Function versions of operators.
```python
import operator
print(operator.add(2, 3), sorted([(1, "b"), (2, "a")], key=operator.itemgetter(1)))
```

---

## 🗃️ Section 28: Copying, Hashing & Data Structures (456–470)

### 🔸 Q456. Object copying?
Creating a duplicate object; assignment `b = a` only copies the reference.

### 🔸 Q457. Shallow copying?
New outer object; inner objects are shared.

### 🔸 Q458. Deep copying?
Recursively copies everything.

### 🔸 Q459. `copy.copy()` vs `copy.deepcopy()`?
```python
import copy
a = [[1, 2], [3]]
s, d = copy.copy(a), copy.deepcopy(a)
a[0][0] = 99
print(s[0][0], d[0][0])   # 99 1
```

### 🔸 Q460. Hashing?
Mapping data to a fixed-size integer used for fast lookups in dicts/sets.

### 🔸 Q461. `hash()`?
```python
print(hash("abc"), hash((1, 2)))
# hash([1]) → TypeError
```
String hashes vary per process (hash randomisation).

### 🔸 Q462. `__eq__()` and `__hash__()`?
Equal objects must have equal hashes. If you define `__eq__` without `__hash__`, the class becomes unhashable.
```python
class P:
    def __init__(s, x): s.x = x
    def __eq__(s, o): return s.x == o.x
    def __hash__(s): return hash(s.x)
```

### 🔸 Q463. Why keys must be hashable?
Hash gives the bucket; if it could change the key would be lost.

### 🔸 Q464. Hash collision?
Two different keys produce the same bucket index.

### 🔸 Q465. How does Python handle collisions?
Open addressing with a perturbed probing sequence; it also resizes the table as it fills. Equality (`==`) confirms the right key.

### 🔸 Q466. Mutable hashable object?
Custom objects are hashable by default (id-based) and mutable. Safe only if the hash/equality don't depend on mutable state.

### 🔸 Q467. `dict` vs `defaultdict`?
`dict` raises `KeyError` for missing keys; `defaultdict` creates default values automatically.

### 🔸 Q468. `list` vs `deque`?
list: O(1) append/pop at end, O(n) at front. deque: O(1) at both ends, slower indexing in the middle.

### 🔸 Q469. Stack?
LIFO structure.
```python
stack = []
stack.append(1); stack.append(2)
print(stack.pop())   # 2
```

### 🔸 Q470. Queue?
FIFO structure — use `deque` (list `pop(0)` is O(n)).
```python
from collections import deque
q = deque(); q.append(1); q.append(2)
print(q.popleft())   # 1
```

---

## 💻 Section 29: Practical Coding & Problem Solving (471–490)

### 🔰 Basic Coding Problems

### 🔸 Q471. Reverse a string without built-in reverse
```python
def rev(s):
    r = ""
    for ch in s: r = ch + r
    return r
print(rev("python"))   # nohtyp
```

### 🔸 Q472. Palindrome check
```python
def is_pal(s):
    s = "".join(c.lower() for c in s if c.isalnum())
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]: return False
        i += 1; j -= 1
    return True
print(is_pal("A man, a plan, a canal: Panama"))   # True
```

### 🔸 Q473. Factorial using recursion
```python
def fact(n):
    if n < 0: raise ValueError
    return 1 if n <= 1 else n * fact(n - 1)
print(fact(5))   # 120
```

### 🔸 Q474. Fibonacci series
```python
def fib(n):
    a, b, out = 0, 1, []
    for _ in range(n):
        out.append(a); a, b = b, a + b
    return out
print(fib(10))
```

### 🔸 Q475. Prime check
```python
def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
print([x for x in range(20) if is_prime(x)])
```

### 🔸 Q476. Second-largest element
```python
def second_largest(l):
    first = second = float("-inf")
    for x in l:
        if x > first: first, second = x, first
        elif first > x > second: second = x
    return second
print(second_largest([5, 9, 2, 9, 7]))   # 7
```

### 🔸 Q477. Remove duplicates without set
```python
def dedupe(l):
    out = []
    for x in l:
        if x not in out: out.append(x)
    return out
print(dedupe([1, 2, 2, 3, 1]))
```

### 🔸 Q478. Character frequency
```python
def freq(s):
    d = {}
    for c in s: d[c] = d.get(c, 0) + 1
    return d
print(freq("hello"))
```

### 🔸 Q479. Common elements of two lists
```python
a, b = [1, 2, 3, 4], [3, 4, 5]
print([x for x in a if x in b])
print(list(set(a) & set(b)))
```

### 🔸 Q480. Sort a dictionary by values
```python
d = {"a": 3, "b": 1, "c": 2}
print(dict(sorted(d.items(), key=lambda kv: kv[1])))
print(dict(sorted(d.items(), key=lambda kv: kv[1], reverse=True)))
```

### 🧪 Intermediate Coding Problems

### 🔸 Q481. Flatten a nested list
```python
def flatten(l):
    out = []
    for x in l:
        out.extend(flatten(x)) if isinstance(x, list) else out.append(x)
    return out
print(flatten([1, [2, [3, 4]], 5]))
```

### 🔸 Q482. Missing number in a list
```python
def missing(l, n):          # list of 1..n with one missing
    return n * (n + 1) // 2 - sum(l)
print(missing([1, 2, 4, 5], 5))   # 3
```

### 🔸 Q483. Duplicate elements
```python
def dups(l):
    seen, d = set(), set()
    for x in l:
        (d if x in seen else seen).add(x)
    return list(d)
print(dups([1, 2, 2, 3, 3, 3]))
```

### 🔸 Q484. Rotate list by K
```python
def rotate(l, k):
    k %= len(l)
    return l[-k:] + l[:-k]
print(rotate([1, 2, 3, 4, 5], 2))   # [4,5,1,2,3]
```

### 🔸 Q485. Longest word in a sentence
```python
s = "Python makes programming enjoyable"
print(max(s.split(), key=len))   # programming
```

### 🔸 Q486. Group anagrams
```python
from collections import defaultdict
def group(words):
    g = defaultdict(list)
    for w in words: g["".join(sorted(w))].append(w)
    return list(g.values())
print(group(["eat", "tea", "tan", "ate", "nat"]))
```

### 🔸 Q487. Merge two dictionaries
```python
a, b = {"x": 1}, {"y": 2, "x": 9}
print({**a, **b})
print(a | b)          # Python 3.9+
```

### 🔸 Q488. Custom iterator
```python
class EvenNumbers:
    def __init__(self, limit): self.limit, self.n = limit, 0
    def __iter__(self): return self
    def __next__(self):
        if self.n > self.limit: raise StopIteration
        v = self.n; self.n += 2; return v
print(list(EvenNumbers(10)))
```

### 🔸 Q489. Fibonacci generator
```python
def fib_gen(limit):
    a, b = 0, 1
    while a < limit:
        yield a
        a, b = b, a + b
print(list(fib_gen(50)))
```

### 🔸 Q490. Decorator that counts function calls
```python
from functools import wraps
def count_calls(fn):
    @wraps(fn)
    def w(*a, **k):
        w.calls += 1
        return fn(*a, **k)
    w.calls = 0
    return w
@count_calls
def hi(): print("hi")
hi(); hi()
print(hi.calls)   # 2
```

---

## 🏢 Section 30: Real-World OOP & Advanced Coding (491–500)

### 🏦 Q491. Bank Account class
```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
    def deposit(self, amt):
        if amt <= 0: raise ValueError("Deposit must be positive")
        self.__balance += amt
    def withdraw(self, amt):
        if amt > self.__balance: raise ValueError("Insufficient funds")
        self.__balance -= amt
    def get_balance(self): return self.__balance

acc = BankAccount("Ali", 1000)
acc.deposit(500); acc.withdraw(200)
print(acc.get_balance())   # 1300
```

### 👔 Q492. Employee Management System
```python
class Employee:
    def __init__(self, eid, name, salary):
        self.eid, self.name, self.salary = eid, name, salary
    def __str__(self): return f"{self.eid}: {self.name} (₹{self.salary})"

class EmployeeManager:
    def __init__(self): self.emps = {}
    def add(self, e): self.emps[e.eid] = e
    def remove(self, eid): self.emps.pop(eid, None)
    def raise_salary(self, eid, pct): self.emps[eid].salary *= 1 + pct / 100
    def show(self):
        for e in self.emps.values(): print(e)

m = EmployeeManager()
m.add(Employee(1, "Ravi", 50000)); m.add(Employee(2, "Neha", 60000))
m.raise_salary(1, 10); m.show()
```

### 🔱 Q493. Multiple inheritance example
```python
class Flyer:
    def fly(self): return "Flying ✈️"
class Swimmer:
    def swim(self): return "Swimming 🏊"
class Duck(Flyer, Swimmer):
    pass
d = Duck(); print(d.fly(), d.swim())
```

### 💳 Q494. Abstract payment processing
```python
from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self, amount): ...
class CreditCard(Payment):
    def pay(self, amount): return f"Paid ₹{amount} by Credit Card 💳"
class UPI(Payment):
    def pay(self, amount): return f"Paid ₹{amount} via UPI 📱"
class PayPal(Payment):
    def pay(self, amount): return f"Paid ₹{amount} via PayPal 🌐"
for p in (CreditCard(), UPI(), PayPal()): print(p.pay(999))
```

### 🎭 Q495. Overriding and polymorphism
```python
class Shape:
    def area(self): return 0
class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return 3.14159 * self.r ** 2
class Rect(Shape):
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h
for s in (Circle(2), Rect(3, 4)): print(type(s).__name__, s.area())
```

### 📚 Q496. Library Management System
```python
class Book:
    def __init__(self, isbn, title, author):
        self.isbn, self.title, self.author, self.available = isbn, title, author, True

class Member:
    def __init__(self, name): self.name, self.borrowed = name, []

class Library:
    def __init__(self): self.books = {}
    def add_book(self, b): self.books[b.isbn] = b
    def issue(self, isbn, member):
        b = self.books.get(isbn)
        if b and b.available:
            b.available = False; member.borrowed.append(b)
            return f"{member.name} borrowed {b.title} 📖"
        return "Not available ❌"
    def give_back(self, isbn, member):
        b = self.books[isbn]; b.available = True; member.borrowed.remove(b)
        return "Returned ✅"

lib, m = Library(), Member("Asha")
lib.add_book(Book(1, "Python 101", "Guido"))
print(lib.issue(1, m)); print(lib.issue(1, m)); print(lib.give_back(1, m))
```

### 🚫 Q497. Custom exception for insufficient balance
```python
class InsufficientBalanceError(Exception):
    def __init__(self, balance, amount):
        super().__init__(f"Balance ₹{balance} is less than ₹{amount}")
class Account:
    def __init__(self, b): self.balance = b
    def withdraw(self, amt):
        if amt > self.balance:
            raise InsufficientBalanceError(self.balance, amt)
        self.balance -= amt
try:
    Account(500).withdraw(1000)
except InsufficientBalanceError as e:
    print("Error:", e)
```

### ➕ Q498. Operator overloading for adding objects
```python
class Money:
    def __init__(self, amt): self.amt = amt
    def __add__(self, other): return Money(self.amt + other.amt)
    def __repr__(self): return f"Money({self.amt})"
print(Money(50) + Money(30))   # Money(80)
```

### 🚪 Q499. Custom context manager
```python
class Timer:
    def __enter__(self):
        import time; self.s = time.perf_counter(); return self
    def __exit__(self, exc_type, exc, tb):
        import time
        print(f"Elapsed {time.perf_counter() - self.s:.4f}s ⏱️")
        return False      # don't suppress exceptions
with Timer(): sum(range(10**6))

# or with contextlib
from contextlib import contextmanager
@contextmanager
def opened(path):
    f = open(path, "w")
    try: yield f
    finally: f.close()
```

### 🎓 Q500. Complete Student Management System
Uses 🔒 encapsulation, 🧬 inheritance, 🎭 polymorphism and 🎨 abstraction.
```python
from abc import ABC, abstractmethod

class Person(ABC):                          # 🎨 Abstraction
    def __init__(self, pid, name):
        self._pid = pid                     # 🔒 protected
        self.name = name
    @abstractmethod
    def role(self): ...
    def __str__(self): return f"[{self.role()}] {self.name} (ID {self._pid})"

class Student(Person):                      # 🧬 Inheritance
    def __init__(self, pid, name):
        super().__init__(pid, name)
        self.__marks = {}                   # 🔒 private
    def add_marks(self, subject, m):
        if not 0 <= m <= 100: raise ValueError("Marks must be 0-100")
        self.__marks[subject] = m
    @property
    def average(self):
        return sum(self.__marks.values()) / len(self.__marks) if self.__marks else 0
    def role(self): return "Student"

class Teacher(Person):
    def __init__(self, pid, name, subject):
        super().__init__(pid, name); self.subject = subject
    def role(self): return f"Teacher of {self.subject}"   # 🎭 Polymorphism

class School:
    def __init__(self): self.people = []
    def enroll(self, p): self.people.append(p)
    def report(self):
        for p in self.people:
            print(p, f"| Avg: {p.average:.1f}" if isinstance(p, Student) else "")

s = School()
st = Student(1, "Aman"); st.add_marks("Math", 90); st.add_marks("Sci", 80)
s.enroll(st); s.enroll(Teacher(2, "Mrs. Rao", "Math"))
s.report()
```

---

# 🎉 Congratulations! You have completed all 500 Python interview questions.

📌 **Study tips:** ✍️ Type every example yourself · 🧪 Modify and break the code · 🔁 Revisit Part 3 before interviews · 🚀 Build small projects.

