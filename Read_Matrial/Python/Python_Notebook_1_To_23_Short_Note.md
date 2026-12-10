# Complete Python Study Guide & Interview Preparation

> **Source Material Analyzed:** All 22 Jupyter Notebooks (`.ipynb`) in `C:\Users\mohit\Desktop\Notebooks` (Notebooks `01` through `21` plus `task_sheet.ipynb`), along with all supporting images (`images/`) and Python source modules (`the_modules/`, `the_packages/`).
>
> **How to Use This Guide:**
> - Read **Parts I–III** to understand every topic from the notebooks in **simple, plain words** with clean, runnable **examples**, key rules, and common gotchas.
> - Practice **Part IV** for **Technical Interviews** (conceptual questions, "predict the output" traps, debugging, and coding challenges).
> - Practice **Part V** for **One-to-One (1:1) Interviews** (conversational deep dives, how to explain concepts clearly to an interviewer, and handling follow-up questions).
> - Review **Part VI** right before an interview as a **5-minute revision cheat sheet**.

---

## Notebook Coverage Map

| # | Notebook File | Core Topic Covered |
|---|---|---|
| 01 | `01 Python spacing importance.ipynb` | Indentation, whitespace, and `INDENT`/`DEDENT` stack parsing |
| 02 | `02 Data types.ipynb` | `None`, Numbers, Sequences (`str`, `tuple`, `bytes`, `list`, `bytearray`), Sets, `dict`, Hashability |
| 03 | `03 Operator precedence.ipynb` | Arithmetic, Bitwise, Comparison, Logical operators, Precedence & Associativity |
| 04 | `04 String formatting.ipynb` | `str.format()`, f-strings, `string.Template`, and when to use each |
| 05 | `05 Conditional statement.ipynb` | `if/elif/else`, Truthy/Falsy values, chained comparisons, `in`, `is` vs `==` |
| 06 | `06 Loops.ipynb` | `for`, `while`, `range()`, `break/continue/pass`, `loop...else`, 5 ways to break nested loops, Recursion |
| 07 | `07 Comprehension.ipynb` | List, Set, and Dict comprehensions, filtering vs transforming, when NOT to use them |
| 08 | `08 Slicing.ipynb` | Positive & negative slicing `[start:stop:step]`, copying, reversing, `del` slicing |
| 09 | `09 Iterables and Iterators.ipynb` | `__iter__`, `__next__`, `StopIteration`, `for`-loop internals, custom iterables/iterators |
| 10 | `10 Itertools.ipynb` | `chain`, `zip`, `zip_longest`, `islice`, `tee`, `map`, `starmap`, `count`, `cycle`, `repeat`, `dropwhile`, `takewhile`, `filter`, `filterfalse`, `compress`, `groupby`, `accumulate`, `product`, `permutations`, `combinations` |
| 11 | `11 Itertools advanced.ipynb` | Memory-efficient chunking/grouping idiom (`[iter(x)] * n` with `zip` / `zip_longest`) |
| 12 | `12 The Mutability.ipynb` | Object references, Mutable vs Immutable memory model, CPython integer caching & string interning |
| 13 | `13 Functions.ipynb` | Built-in vs user-defined functions, `None` return, positional/keyword/default args, `*args`, `**kwargs`, `lambda` |
| 14 | `14 the modules.ipynb` | Modules, 4 import styles, `__name__ == "__main__"`, circular imports & fixes, `sys.path` |
| 15 | `15 The packages.ipynb` | Packages, `__init__.py`, subpackages, `from package import *` and `__all__` |
| 16 | `16 errors and execptions.ipynb` | Syntax errors vs exceptions, `try/except/finally`, `raise`, `args`, `finally` return override |
| 17 | `17 Collections.ipynb` | `ChainMap`, `Counter`, `deque`, `defaultdict`, `namedtuple`, `OrderedDict`, `UserDict/List/String` |
| 18 | `18 OOP.ipynb` | Classes, `__init__`, `self`, class vs instance variables, `@classmethod`, `@staticmethod`, inheritance, MRO, name mangling, dunder methods, `@property` |
| 19 | `19 Understanding python bytecode.ipynb` | Python execution pipeline and inspecting bytecode with `dis.dis()` |
| 20 | `20 Decorators.ipynb` | First-class functions, closures, `@syntax`, stacking order, `*args/**kwargs`, `functools.wraps` |
| 21 | `21 Scope _ Namespaces.ipynb` | `locals()`, `globals()`, `global`, `nonlocal`, Namespaces, and the LEGB rule |
| 22 | `task_sheet.ipynb` | Practical exercises: Calculator, Student Result, 10 Patterns, Stack/Queue/Deque, Sorting & Searching, Deduplication, Banking System |

---

## Table of Contents

- [Part I: Core Python Foundations (Notebooks 01–08)](#part-i-core-python-foundations-notebooks-0108)
  - [1. Python Spacing & Indentation](#1-python-spacing--indentation)
  - [2. Python Data Types](#2-python-data-types)
  - [3. Operators, Precedence & Associativity](#3-operators-precedence--associativity)
  - [4. String Formatting](#4-string-formatting)
  - [5. Conditional Statements](#5-conditional-statements)
  - [6. Loops & Recursion](#6-loops--recursion)
  - [7. Comprehensions](#7-comprehensions)
  - [8. Slicing](#8-slicing)
- [Part II: Iteration, Memory, Functions & Modularity (Notebooks 09–16)](#part-ii-iteration-memory-functions--modularity-notebooks-0916)
  - [9. Iterables and Iterators](#9-iterables-and-iterators)
  - [10. The `itertools` Module](#10-the-itertools-module)
  - [11. Advanced `itertools`: The Grouper Idiom](#11-advanced-itertools-the-grouper-idiom)
  - [12. Mutability & Python's Memory Model](#12-mutability--pythons-memory-model)
  - [13. Functions, Arguments & Lambdas](#13-functions-arguments--lambdas)
  - [14. Modules, Imports & Circular Imports](#14-modules-imports--circular-imports)
  - [15. Packages & `__all__`](#15-packages--__all__)
  - [16. Errors and Exceptions](#16-errors-and-exceptions)
- [Part III: Advanced Python, Internals & Practice Tasks (Notebooks 17–22)](#part-iii-advanced-python-internals--practice-tasks-notebooks-1722)
  - [17. The `collections` Module](#17-the-collections-module)
  - [18. Object-Oriented Programming (OOP)](#18-object-oriented-programming-oop)
  - [19. Understanding Python Bytecode](#19-understanding-python-bytecode)
  - [20. Decorators](#20-decorators)
  - [21. Scope, Namespaces & The LEGB Rule](#21-scope-namespaces--the-legb-rule)
  - [22. Task Sheet Solutions & Architecture Guide](#22-task-sheet-solutions--architecture-guide)
- [Part IV: Technical Interview Questions](#part-iv-technical-interview-questions)
  - [Section A: Core Conceptual & Internals Questions (25 High-Frequency Q&As)](#section-a-core-conceptual--internals-questions-25-high-frequency-qas)
  - [Section B: "Predict the Output & Why?" Tricky Code Round (15 Classic Traps)](#section-b-predict-the-output--why-tricky-code-round-15-classic-traps)
  - [Section C: Hands-On Coding & Debugging Interview Challenges (10 Practical Problems)](#section-c-hands-on-coding--debugging-interview-challenges-10-practical-problems)
- [Part V: One-to-One (1:1) Conversational Interview Questions](#part-v-one-to-one-11-conversational-interview-questions)
- [Part VI: 5-Minute Pre-Interview Cheat Sheet](#part-vi-5-minute-pre-interview-cheat-sheet)

---

# Part I: Core Python Foundations (Notebooks 01–08)

## 1. Python Spacing & Indentation
*Source: `01 Python spacing importance.ipynb`*

### In Simple Words
In languages like C, C++, or Java, you group lines of code into blocks using curly braces `{ ... }`. **Python does not use curly braces for code blocks — it uses leading spaces (indentation).** Think of indentation like an outline or bullet list: everything shifted to the right belongs inside the heading above it. The standard convention (PEP 8) is **4 spaces per indentation level**.

### How Python Parses Indentation Internally (The Indentation Stack)
When Python reads your file line by line, its tokenizer keeps a **stack of indentation numbers**:
1. Before reading line 1, Python pushes `0` onto the stack (never popped).
2. At each logical line, it counts the leading spaces and compares that number to the top of the stack:
   - **Equal:** Same block — nothing changes.
   - **Larger:** New inner block — push the number onto the stack and emit an `INDENT` token.
   - **Smaller:** Block(s) ended — pop all larger numbers off the stack and emit one `DEDENT` token per popped number. If the new indentation doesn't match any number on the stack, Python raises `IndentationError`.
3. At the end of the file, Python emits a `DEDENT` for every remaining level above `0`.

### Simple Example
```python
for i in range(4):            # Indent = 0 (Stack: [0])
    if i == 0:                # Indent = 4 -> INDENT (Stack: [0, 4])
        print("First:", i)    # Indent = 8 -> INDENT (Stack: [0, 4, 8])
    elif i == 3:              # Indent = 4 -> DEDENT (Stack: [0, 4])
        print("Last:", i)     # Indent = 8 -> INDENT (Stack: [0, 4, 8])
    else:                     # Indent = 4 -> DEDENT (Stack: [0, 4])
        print("Middle:", i)   # Indent = 8 -> INDENT (Stack: [0, 4, 8])
# End of file -> two DEDENT tokens back to [0]
```
**Output:**
```text
First: 0
Middle: 1
Middle: 2
Last: 3
```

> **Key Rule:** Never mix tabs and spaces in the same file (Python 3 raises `TabError`). Always configure your editor to insert 4 spaces.

---

## 2. Python Data Types
*Source: `02 Data types.ipynb`*

### In Simple Words
Data types tell Python what kind of information a value holds (numbers, text, lists, lookup tables, etc.) and what operations are allowed on it. In Python, **everything is an object**, and every type falls into a clear category: `None`, Numbers, Sequences, Sets, or Mappings.

### A. `None` (`NoneType`)
- Represents the **absence of a value** (similar to `null` in other languages).
- There is only **one** `None` object in Python (a singleton) — always check using `x is None`, not `x == None`.
- Functions without an explicit `return` automatically return `None`.
- Its truth value is `False`.

### B. Numbers (`numbers.Number`) — Always Immutable
| Type | Category | Simple Explanation | Example |
|---|---|---|---|
| `int` | `numbers.Integral` | Whole numbers with **unlimited size** (bounded only by available RAM). Negatives act like infinite 2's complement sign bits. | `42`, `-99999999999999` |
| `bool` | `numbers.Integral` | Only two singleton objects: `True` and `False`. **`bool` is a subclass of `int`** (`True == 1`, `False == 0`). | `True + True` -> `2` |
| `float` | `numbers.Real` | Machine-level double-precision decimal numbers (64-bit IEEE 754). | `3.14`, `7.0` |
| `complex` | `numbers.Complex` | Pair of floats for real & imaginary parts, accessed via read-only `z.real` and `z.imag`. | `z = 3 + 4j` (`z.real == 3.0`) |

> **Subtle Gotcha from Notebook 02:** Because `bool` is a subclass of `int`, `1 == True` and `0 == False`. So `[1, 2, 0, True].count(True)` returns **`2`** (counts both `1` and `True`), and sorting `[1, 0, True, False]` works without error (`[0, False, 1, True]`)!

### C. Sequences (Ordered, Indexed from 0, Support `len()` & Slicing)

#### 1. Immutable Sequences (Cannot Be Modified In-Place)
- **String (`str`)**: Sequence of **Unicode code points**. Python has **no separate `char` type** — a single character is just a `str` of length 1.
  - `ord('A')` -> `65` (character to Unicode integer `0` to `0x10FFFF`).
  - `chr(65)` -> `'A'` (integer to length-1 string).
  - `str.encode('utf-8')` -> converts `str` to `bytes`; `bytes.decode('utf-8')` -> back to `str`.
  - Helper checks like `.isalnum()` return `True` only if all characters are letters/digits (spaces make it `False`).
- **Tuple (`tuple`)**: Ordered, immutable collection created by **commas** (parentheses are optional except for empty `()`).
  - **Single-element tuple trap:** `c = (1,)` or `c = 1,` is a tuple, whereas `(1)` is just the integer `1`!
  - Supports `+` (concatenation), `*` (repetition), `len()`, and `in`.
- **Bytes (`bytes`)**: Immutable array of raw bytes (`0–255`), e.g., `b"hello"`.

#### 2. Mutable Sequences (Can Be Modified In-Place)
- **List (`list`)**: Ordered, mutable, heterogeneous collection (`[1, 'x', True, None]`). Modifying a list in-place keeps its memory address (`id()`) unchanged.
  - Key methods: `append(x)` (adds one item), `extend(iterable)` (adds all items in-place vs `+` which creates a **new** list), `insert(i, x)`, `count(x)`, `index(x)`, `pop()` (removes & returns last item), `remove(x)` (removes **first** matching occurrence), `reverse()` (in-place), `sort()` (in-place), `clear()`.
- **Bytearray (`bytearray`)**: Mutable counterpart to `bytes`, created with `bytearray(...)`.

### D. Set Types (Unordered, Unique, Hashable Elements Only — No Indexing)
- **`set`** (Mutable): Great for **fast O(1) membership testing**, **removing duplicates**, and math operations (`|` union, `&` intersection, `-` difference, `^` symmetric difference).
  - Create empty set with `set()` (NOT `{}` — `{}` creates an empty `dict`!).
  - `add(x)`, `update(iterable)`, `clear()`.
  - **`remove(x)` vs `discard(x)`**: `remove(x)` raises `KeyError` if `x` is missing; `discard(x)` safely does nothing!
- **`frozenset`** (Immutable): Created via `frozenset([1, 2, 3])`. Because it is immutable & hashable, **a `frozenset` can be placed inside another `set` or used as a `dict` key** (a regular `set` cannot!).

### E. Mappings (`dict`)
- Stores `key: value` pairs. The dictionary itself is **mutable**, but **keys must be hashable (immutable)** because hash tables rely on a key's hash never changing.
- **What makes an object hashable?**
  1. It has a hash value (`__hash__()`) that **never changes** during its lifetime.
  2. It can be compared for equality (`__eq__()`).
  3. Objects that compare equal (`a == b`) **must** have the same hash (`hash(a) == hash(b)`).
- **Safe access:** `d['key']` raises `KeyError` if missing; `d.get('key', 'default')` safely returns the default (or `None`). For nested dicts, chain `d.get(123, {}).get('password')`!
- **Removal:** `d.pop('key', default)` removes by key; `d.popitem()` removes and returns the last inserted `(key, value)` tuple.

### Simple Example
```python
# String immutability vs variable rebinding
text = "hello"
# text[0] = "H"          # TypeError: 'str' object does not support item assignment
text = "Hello"           # Valid: creates a NEW string object and rebinds 'text'

# List in-place mutation (same memory id)
nums = [1, 2, 3]
old_id = id(nums)
nums.append(4)
print(nums, id(nums) == old_id)          # [1, 2, 3, 4] True

# Tuple single-element comma rule
single_tuple = (42,)
print(type(single_tuple))                # <class 'tuple'>

# Set & Frozenset
unique_tags = {"python", "data", "python"}
unique_tags.discard("missing_tag")       # No error!
frozen = frozenset([1, 2])
cache = {frozen: "valid dict key"}       # Works because frozenset is hashable

# Safe nested dict lookup
users = {101: {"username": "alex", "balance": 500}}
print(users.get(101, {}).get("balance")) # 500
print(users.get(999, {}).get("balance")) # None (no crash!)
```

---

## 3. Operators, Precedence & Associativity
*Source: `03 Operator precedence.ipynb`, `images/operators.png`, `images/operator_precendence.png`*

### In Simple Words
- **Operators** are symbols (`+`, `*`, `and`, `is`, `&`, etc.) that perform actions on values.
- **Precedence** decides **which operator runs first** when different operators appear in the same expression (just like BODMAS/PEMDAS in math).
- **Associativity** decides **direction** (left-to-right vs right-to-left) when two operators have the **exact same precedence**.

### Operator Categories
1. **Arithmetic:** `+`, `-`, `*`, `/` (always returns `float`), `//` (floor division), `%` (modulo/remainder), `**` (exponentiation), unary `+x` / `-x`, `@` (matrix multiplication).
2. **Bitwise (works on binary bits):** `<<` (left shift: `15 << 2 == 60`), `>>` (right shift: `15 >> 2 == 3`), `&` (AND), `|` (OR), `^` (XOR), `~` (NOT).
3. **Comparison, Identity & Membership:** `==`, `!=`, `<`, `>`, `<=`, `>=`, `is`, `is not`, `in`, `not in`.
   - `7 == 7.0` is `True` (same numeric value), but `7 is 7.0` is `False` (different objects/types in memory).
4. **Logical:** `not`, `and`, `or` (evaluated lazily with **short-circuiting**).

### Python Operator Precedence Table (Highest to Lowest)
| Priority | Operators | Meaning | Associativity |
|---|---|---|---|
| 1 (Highest) | `()` | Parentheses | Left-to-Right |
| 2 | `**` | Exponentiation | **Right-to-Left** |
| 3 | `+x`, `-x`, `~x` | Unary plus, Unary minus, Bitwise NOT | Right-to-Left |
| 4 | `*`, `/`, `//`, `%` | Multiplication, Division, Floor division, Modulo | Left-to-Right |
| 5 | `+`, `-` | Addition, Subtraction | Left-to-Right |
| 6 | `<<`, `>>` | Bitwise shift operators | Left-to-Right |
| 7 | `&` | Bitwise AND | Left-to-Right |
| 8 | `^` | Bitwise XOR | Left-to-Right |
| 9 | `\|` | Bitwise OR | Left-to-Right |
| 10 | `==`, `!=`, `>`, `>=`, `<`, `<=`, `is`, `is not`, `in`, `not in` | Comparisons, Identity, Membership | Chained (`a < b < c`) |
| 11 | `not` | Logical NOT | Right-to-Left |
| 12 | `and` | Logical AND | Left-to-Right |
| 13 (Lowest) | `or` | Logical OR | Left-to-Right |

### Simple Example & Step-by-Step Trace
```python
# 1. Right-to-left associativity of **
print(10 ** 3 ** 2)   # 10 ** (3 ** 2) = 10 ** 9 = 1000000000

# 2. Left-to-right associativity of /
print(12 / 3 / 4)     # (12 / 3) / 4 = 4.0 / 4 = 1.0

# 3. Leap-year check (precedence: % -> == / != -> and -> or)
year = 2018
is_leap = year % 4 == 0 and year % 100 != 0 or year % 400 == 0
# Step 1 (%):   2 == 0 and 18 != 0 or 18 == 0
# Step 2 (==):  False and True or False
# Step 3 (and): False or False
# Step 4 (or):  False
print(is_leap)        # False
```

#### Worked Solutions to Notebook 03 Exercises
1. `17 / 2 * 3 + 2` -> `(8.5 * 3) + 2` = **`27.5`**
2. `2 + 17 / 2 * 3` -> `2 + (8.5 * 3)` = **`27.5`**
3. `19 % 4 + 15 / 2 * 3` -> `3 + (7.5 * 3)` = **`25.5`**
4. `(15 + 6) - 10 * 4` -> `21 - 40` = **`-19`**
5. `17 / 2 % 2 * 3**3` -> `((8.5 % 2) * 27)` = `0.5 * 27` = **`13.5`**
6. `2 ** 3 % 4 / 5 + 6 * 3 ** 2` -> `((8 % 4) / 5) + (6 * 9)` = `0.0 + 54` = **`54.0`**
7. `2 * 3 ** 2 + 4 ** 3` -> `(2 * 9) + 64` = **`82`**

---

## 4. String Formatting
*Source: `04 String formatting.ipynb`, `images/string_format.png`*

### In Simple Words
String formatting lets you cleanly plug variables and expressions into text templates instead of gluing pieces together with messy `+` signs and `str()` calls. Python gives you **three main tools** (covered in Notebook 04), each suited to a specific job.

### The 3 String Formatting Approaches
1. **`str.format()` (New-Style Formatting)**:
   - Supports empty `{}` placeholders, positional indices `{1} {0}`, keyword arguments `{price:.2f}`, alignment (`{:<20}` left, `{:>20}` right, `{:^20}` center), and **conversion flags**:
     - `!s` calls `str()`
     - `!r` calls `repr()`
     - `!a` calls `ascii()` (escapes non-ASCII chars like `'µ'` -> `'\\xb5'`)
2. **f-Strings / Literal String Interpolation (Python 3.6+)**:
   - Prefix the string with `f"..."` and put any valid Python expression directly inside `{...}`.
   - Fastest, shortest, and most readable for everyday code.
3. **Template Strings (`string.Template`)**:
   - Uses `$placeholder` syntax and `.substitute(...)`.
   - Simpler and intentionally less powerful — **cannot execute arbitrary expressions or traverse object attributes**, making it the **safest choice for untrusted user-supplied format strings**!

### Decision Rule: What to Use and When? *(from `images/string_format.png`)*
- **Is the format string supplied by an untrusted user?** -> **YES:** Use **`string.Template`** (prevents security leaks!).
- **NO -> Are you on Python 3.6+?** -> **YES:** Use **f-Strings** (`f"..."`).
- **NO (older Python < 3.6)?** -> Use **`str.format()`**.

### Simple Example
```python
from string import Template

# 1. str.format() with positional, precision, alignment, and conversion flags
price = 49.3489
print("Item: {:<10} | Price: ${:.2f}".format("Book", price))
# Output: Item: Book       | Price: $49.35

item = [1, "µ"]
print("str={!s}, repr={!r}, ascii={!a}".format(item, item, item))
# Output: str=[1, 'µ'], repr=[1, 'µ'], ascii=[1, '\xb5']

# 2. f-Strings (Python 3.6+)
a, b = 10, 3
print(f"{a} ** {b} = {a ** b}")
# Output: 10 ** 3 = 1000

# 3. Template Strings (safe for user-supplied templates)
tmpl = Template("Hello $user, your order #$order_id is ready.")
print(tmpl.substitute(user="Mohit", order_id=405))
# Output: Hello Mohit, your order #405 is ready.
```

---

## 5. Conditional Statements
*Source: `05 Conditional statement.ipynb`*

### In Simple Words
Conditional statements (`if`, `elif`, `else`) let your program make decisions and take different paths depending on whether a condition evaluates to **Truthy** or **Falsy**.
- **`if`** runs its block if its condition is Truthy.
- **`elif`** (else-if) checks another condition **only if** all earlier `if`/`elif` conditions were Falsy.
- **`else`** runs its block **only if** all prior `if`/`elif` conditions were Falsy.

### Key Rules & Gotchas
- **Truthy vs Falsy:**
  - **Falsy values:** `False`, `None`, `0`, `0.0`, `""` (empty string), `[]`, `()`, `{}`, `set()`.
  - **Truthy values:** Everything else — including `" "` (a string containing a single space!) and non-zero numbers.
- **Chained Comparisons (Pythonic):** Write `b < a < c` instead of `(b < a) and (a < c)`.
- **Membership with `in`:**
  - On a `list`/`tuple`/`set`: checks elements.
  - On a `str`: checks **substrings** (`"to t" in "Welcome to the world"` -> `True`).
  - On a `dict`: checks **keys** by default (`"this" in some_dict`). To check values, explicitly use `2 in some_dict.values()`.
- **Equality (`==`) vs Identity (`is`):**
  - `==` compares **values** (`100 == 100.0` -> `True`).
  - `is` compares **memory identity / same object** (`100 is 100.0` -> `False`).
  - **Runtime Input Trap (Notebook 05):** Two literal strings `a = "asdf"; b = "asdf"` may share the same memory object (`a is b` -> `True` due to interning), but `b = input()` typed as `"asdf"` creates a brand-new runtime object, so `a is b` is **`False`**! Always use `==` to compare strings/numbers, and reserve `is` for `None` or explicit identity checks.

### Simple Example
```python
a, b, c = 10, 12, 2

# Finding the middle number using chained comparisons
if b < a < c or c < a < b:
    print(f"{a} is the middle number")
elif a < b < c or c < b < a:
    print(f"{b} is the middle number")
else:
    print(f"{c} is the middle number")
# Output: 10 is the middle number

# Dict membership checks keys, not values
data = {"python": 1, "java": 2}
print("python" in data)           # True (key check)
print(2 in data)                  # False (2 is a value, not a key)
print(2 in data.values())         # True
```

---

## 6. Loops & Recursion
*Source: `06 Loops.ipynb`*

### In Simple Words
Loops let you repeat a block of code automatically without copy-pasting it.
- Use a **`for` loop** when you have a collection/sequence (`list`, `tuple`, `dict`, `str`, `range`) and want to process each item.
- Use a **`while` loop** when you want to keep repeating **as long as a condition stays True** (and you may not know upfront how many times it will run).
- **Recursion** is when a function solves a problem by **calling itself** on a smaller sub-problem until it reaches a **base case**.

### Essential Loop Concepts
1. **`range(start, stop, step)`**:
   - `stop` is **exclusive** (`range(10)` gives `0..9`; `range(1, 11)` gives `1..10`).
   - Supports negative steps to count backward: `range(0, -10, -3)` -> `0, -3, -6, -9`.
2. **Iterating over a `dict`**:
   - `for k in d:` -> keys
   - `for v in d.values():` -> values
   - `for k, v in d.items():` -> key-value pairs
   - *Never* force index-based `while` loops over dicts — use `for`.
3. **`break`, `continue`, `pass`**:
   - `break`: immediately exits the **innermost** enclosing loop.
   - `continue`: skips the rest of the current iteration and jumps to the next iteration.
   - `pass`: does nothing (a syntactic placeholder for empty functions, classes, or branches).
4. **`else` Clause on `for` and `while` Loops**:
   - Think of loop `else` as **"no-break"**!
   - Runs **ONLY if the loop completed naturally** (iterable exhausted or `while` condition became `False`) and **did NOT hit `break`**.
   - Perfect for search / primality checks without needing a boolean flag!

### 5 Ways to Break Out of Nested Loops *(All 5 from Notebook 06)*
Because `break` only exits the **innermost** loop, here are the 5 patterns taught in the notebook:

```python
# Pattern 1: Boolean Flag
stop = False
for i in range(5):
    for j in range(5):
        if i * j == 6:
            stop = True
            break
    if stop:
        break

# Pattern 2: Custom Exception
class ExitLoops(Exception):
    pass

try:
    for i in range(5):
        for j in range(5):
            if i * j == 6:
                raise ExitLoops
except ExitLoops:
    pass

# Pattern 3: Wrap in a Function & use return (Cleanest in real code!)
def find_pair():
    for i in range(5):
        for j in range(5):
            if i * j == 6:
                return (i, j)
print("Found:", find_pair())

# Pattern 4: Smart for...else + continue + break trick
for i in range(5):
    for j in range(5):
        if i * j == 6:
            break       # breaks inner loop -> skips inner else -> hits outer break!
    else:
        continue        # runs only if inner loop did NOT break
    break

# Pattern 5: Wrap nested loops in a Generator (yield)
def grid_stream():
    for i in range(5):
        for j in range(5):
            yield (i, j)

for pair in grid_stream():
    if pair[0] * pair[1] == 6:
        break
```

### `for...else` Prime Check & Recursion Example
```python
# Prime check using for...else (no extra flag variable!)
n = 37
for d in range(2, int(n ** 0.5) + 1):
    if n % d == 0:
        print(f"{n} is divisible by {d}")
        break
else:
    print(f"{n} is a prime number")
# Output: 37 is a prime number

# Recursion: Fibonacci (base case + recursive case)
def fib(n):
    if n <= 1:                      # Base case stops infinite recursion
        return n
    return fib(n - 1) + fib(n - 2)  # Recursive call

print([fib(i) for i in range(7)])   # [0, 1, 1, 2, 3, 5, 8]
```

---

## 7. Comprehensions
*Source: `07 Comprehension.ipynb`*

### In Simple Words
A **comprehension** is a compact, readable, single-line shortcut for building a new `list`, `set`, or `dict` out of an existing iterable — replacing boilerplate `result = []` + `for` + `.append()` loops.

### The 3 Core Components
`[ expression  for  member  in  iterable ]`
1. **`expression`**: what value to compute/store for each item.
2. **`member`**: the loop variable representing one element.
3. **`iterable`**: the source sequence/collection you are reading from.

### Filtering vs. Transforming Conditionals (Very Common Exam/Interview Distinction!)
- **Filter items (`if` at the END):** Only keeps elements that match the condition.
  `[x for x in iterable if condition]`
- **Transform items (`if...else` in the FRONT):** Keeps EVERY element, choosing which value to put in its place.
  `[val_if_true if condition else val_if_false for x in iterable]`

### Simple Examples (List, Set & Dict Comprehensions)
```python
import math

# 1. Basic list comprehension
squares = [n * n for n in range(1, 6)]
# [1, 4, 9, 16, 25]

# 2. Filtering (if at the end)
evens = [n for n in range(1, 11) if n % 2 == 0]
# [2, 4, 6, 8, 10]

# 3. Transforming (if/else at the front): cube odd numbers, square even numbers
mixed = [i ** 3 if i % 2 else i ** 2 for i in range(1, 7)]
# [1, 4, 27, 16, 125, 36]

# 4. Set comprehension (automatic deduplication)
sentence = "Get me all the unique vowels!"
unique_vowels = {ch for ch in sentence.lower() if ch in "aeiou"}
# {'a', 'e', 'i', 'o', 'u'}

# 5. Dictionary comprehension
roots = {n: round(math.sqrt(n), 2) for n in range(1, 6)}
# {1: 1.0, 2: 1.41, 3: 1.73, 4: 2.0, 5: 2.24}
```

### When NOT to Use Comprehensions
- **Pure side effects** (e.g., `[print(x) for x in items]`): creates a wasted list of `[None, None, ...]` — use a regular `for` loop!
- **Huge datasets:** a list comprehension loads **everything into RAM at once** — use a generator expression `(x for x in huge)` or `itertools` instead.
- **Deeply nested / complex logic:** if it hurts readability, write a clear `for` loop. Clean code beats "clever" code.

---

## 8. Slicing
*Source: `08 Slicing.ipynb`*

### In Simple Words
Just like slicing a loaf of bread cuts out a piece of it, **slicing in Python cuts out a subsequence** from any ordered sequence (`list`, `str`, `tuple`) using `seq[START : END : STEP]`.
- **`START`** is **inclusive** (where the cut begins).
- **`END`** is **exclusive** (where the cut stops — this index is NOT included).
- **`STEP`** is the jump size added to the index each time (defaults to `1`). Negative steps walk **backward** from right to left.

### Complete Slice Cheat Sheet (Assuming `a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`)
| Syntax | Meaning | Result on `a` |
|---|---|---|
| `a[:]` | Shallow copy of all elements | `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]` |
| `a[5:]` | From index 5 to the end | `[6, 7, 8, 9, 10]` |
| `a[:5]` | From index 0 up to (excluding) 5 | `[1, 2, 3, 4, 5]` |
| `a[4:7]` | Index 4, 5, 6 (excludes 7) | `[5, 6, 7]` |
| `a[3:7:2]` | Index 3 to 6, stepping by 2 | `[4, 6]` |
| `a[::2]` | Every 2nd element from start | `[1, 3, 5, 7, 9]` |
| `a[-5:]` | Last 5 elements | `[6, 7, 8, 9, 10]` |
| `a[:-2]` | Everything except the last 2 elements | `[1, 2, 3, 4, 5, 6, 7, 8]` |
| `a[-7:-4]` | From 7th-last up to 4th-last (`-i < -j`) | `[4, 5, 6]` |
| `a[-3:-7:-2]` | Walk backward from `-3` to `-6` by `-2` (`-i > -j`) | `[8, 6]` |
| `a[::-1]` | Reverse the entire sequence | `[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]` |
| `a[::-2]` | Every 2nd element in reverse | `[10, 8, 6, 4, 2]` |

### Simple Example: Copying & Deleting with Slices
```python
nums = [1, 2, 3, 4, 5]

# Shallow copy (new list object)
copy_nums = nums[:]
print(copy_nums is nums)       # False

# Reversing a string or list
print("python"[::-1])          # 'nohtyp'
print(nums[-1:-6:-1])          # [5, 4, 3, 2, 1]

# del slice vs del variable
del nums[::2]                  # Deletes elements at indices 0, 2, 4 in-place
print(nums)                    # [2, 4]

del nums[:]                    # Empties the list in-place (variable still exists!)
print(nums)                    # []

del nums                       # Deletes the variable name itself -> print(nums) raises NameError!
```

---

# Part II: Iteration, Memory, Functions & Modularity (Notebooks 09–16)

## 9. Iterables and Iterators
*Source: `09 Iterables and Iterators.ipynb` (including embedded Python Docs diagram)*

### In Simple Words
Think of a **book** and a **bookmark**:
- An **Iterable** is like the **book** — it holds (or represents) items and can be looped over (e.g., `list`, `tuple`, `dict`, `str`, `set`). Technically, it implements `__iter__()`, which hands you a fresh bookmark (an **Iterator**).
- An **Iterator** is like the **bookmark** — it remembers where you currently are and fetches **one item at a time** on demand. Technically, it implements **both** `__next__()` (returns the next item, or raises `StopIteration` when done) **and** `__iter__()` (which returns `self`).

> **Golden Rule:** **Every Iterator is an Iterable** (because it implements `__iter__()`), **but NOT every Iterable is an Iterator** (for example, a `list` has `__iter__()`, NOT `__next__()`).

### How Python's `for` Loop Actually Works Under the Hood
When you write `for item in a_list:`, Python secretly executes:
```python
a_list = [1, 2, 3]
iterator = iter(a_list)          # 1. Calls a_list.__iter__()
while True:
    try:
        item = next(iterator)    # 2. Calls iterator.__next__()
        print(item, end=" ")
    except StopIteration:        # 3. Stops cleanly when exhausted
        break
# Output: 1 2 3
```

### Iterable vs. Iterator Comparison Table
| Feature | Iterable (e.g., `list`, `str`, `dict`) | Iterator (e.g., `iter(list)`, generators) |
|---|---|---|
| Required Method(s) | Implements `__iter__()` | Implements `__iter__()` (returns `self`) AND `__next__()` |
| Can loop with `for`? | Yes (creates a fresh iterator each time) | Yes (single pass — once exhausted, appears empty!) |
| Supports `len()`? | Usually yes (containers) | **No** (`TypeError`) |
| Supports `next()`? | **No** (`TypeError`) | **Yes** (returns next item or raises `StopIteration`) |
| Memory behavior | Holds all elements in memory | **Lazy** — produces/fetches one item at a time |

### Simple Example: Building a Custom Iterable & Iterator
```python
# Approach 1: Separate Iterable and Iterator classes (reusable in multiple loops!)
class TeamIterator:
    def __init__(self, team):
        self._team = team
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index < len(self._team._members):
            member = self._team._members[self._index]
            self._index += 1
            return member
        raise StopIteration

class Team:
    def __init__(self):
        self._members = []

    def add_members(self, members):
        self._members.extend(members)

    def __iter__(self):
        return TeamIterator(self)     # Fresh iterator on every loop!

# Approach 2: Simplified Delegation (reusing list's built-in iterator)
class SimpleTeam:
    def __init__(self, members):
        self._members = list(members)

    def __iter__(self):
        return iter(self._members)    # Delegates directly to list_iterator

team = Team()
team.add_members(["Sam", "John", "Marshal"])
for m in team:
    print(m, end=" ")                 # Sam John Marshal
print("\nIs Sam in team?", "Sam" in team)  # True (works automatically via __iter__!)
```

> **Exhaustion Trap:** Looping twice over a `list` works both times because `iter(my_list)` creates a new iterator each time. Looping twice over an `iterator` prints nothing the second time because it is already exhausted!

---

## 10. The `itertools` Module
*Source: `10 Itertools.ipynb`*

### In Simple Words
`itertools` is Python's standard library toolbox of **fast, memory-efficient ("lazy") building blocks** for working with iterators. Instead of building huge intermediate lists in RAM, `itertools` functions compute items **one by one on demand**, letting you process gigabytes of data or even **infinite sequences** safely.

### Complete Reference of Functions Covered in Notebook 10

#### 1. Merging & Splitting Iterators
- **`chain(*iterables)`**: Glues multiple iterables together sequentially without copying them into one big list.
- **`chain.from_iterable(iterable_of_iterables)`**: Lazily flattens an iterable (or generator!) whose sub-iterables aren't even known ahead of time.
- **`zip(*iterables)`** *(built-in)*: Pairs elements position-by-position into tuples; **stops when the shortest iterable runs out**.
- **`zip_longest(*iterables, fillvalue=None)`**: Pairs elements until the **longest** iterable finishes, padding shorter ones with `fillvalue`.
- **`islice(iterable, stop)` / `islice(iterable, start, stop, step)`**: Slices **any** iterable or iterator (even `dict` keys, generators, or infinite streams where `obj[1:5]` doesn't work!).
- **`tee(iterable, n=2)`**: Splits one iterator into `n` independent iterators so multiple consumers can walk the same stream at different speeds.

#### 2. Converting Inputs
- **`map(func, *iterables)`** *(built-in)*: Lazily applies `func` to each item (or parallel items across multiple iterables).
- **`starmap(func, iterable_of_tuples)`**: Like `map()`, but unpacks each tuple element using `*` as arguments to `func` (e.g., `starmap(pow, [(2, 3), (3, 2)])` -> `8, 9`).

#### 3. Producing New Values (Infinite Iterators — Always Break or Slice!)
- **`count(start=0, step=1)`**: Counts forever (`0, 1, 2, ...`). Supports floats and negative steps (`count(5, -0.5)`).
- **`cycle(iterable)`**: Repeats an iterable's elements forever (`'a', 'b', 'c', 'a', 'b', ...`). *Note: caches all items of the iterable in memory.*
- **`repeat(obj, times=None)`**: Repeats `obj` endlessly, or exactly `times` times.

#### 4. Filtering Iterators
- **`dropwhile(predicate, iterable)`**: Drops items **only while** `predicate(x)` is `True`; the moment it turns `False` once, yields **every remaining item** untouched!
- **`takewhile(predicate, iterable)`**: Opposite of `dropwhile` — yields items while `predicate(x)` is `True` and **stops immediately** at the first `False`.
- **`filter(predicate, iterable)`** *(built-in)*: Tests **every** item and keeps those where `predicate(x)` is `True`.
- **`filterfalse(predicate, iterable)`**: Opposite of `filter` — keeps items where `predicate(x)` is `False`.
- **`compress(data, selectors)`**: Filters `data` using a parallel iterable of boolean flags (`True` keeps, `False` skips).

#### 5. Grouping Data
- **`groupby(iterable, key=None)`**: Groups **consecutive** items that share the same key.
  - **CRITICAL GOTCHA:** Input **MUST be sorted by the key first**! Otherwise identical keys separated by another key form separate groups.

#### 6. Combining & Combinatorics
- **`accumulate(iterable, func=operator.add)`**: Yields running cumulative results (running sum for numbers, running concatenation for strings).
- **`product(*iterables, repeat=1)`**: Cartesian product (equivalent to nested `for` loops).
- **`permutations(iterable, r=None)`**: Ordered arrangements of length `r` (`('a', 'b')` != `('b', 'a')`).
- **`combinations(iterable, r)`**: Unordered selections of length `r` without repeating elements (`r` is required; `('a', 'b')` only).
- **`combinations_with_replacement(iterable, r)`**: Unordered selections allowing the same element to be picked multiple times (`('a', 'a')`, `('a', 'b')`, ...).

### Simple Examples
```python
from itertools import (
    chain, zip_longest, islice, tee, count, cycle, repeat,
    dropwhile, takewhile, filterfalse, compress, groupby,
    accumulate, product, permutations, combinations, combinations_with_replacement
)

# 1. chain & zip_longest
print(list(chain([1, 2], ['a', 'b'])))                      # [1, 2, 'a', 'b']
print(list(zip_longest([1, 2], ['a', 'b', 'c'], fillvalue=0)))
# [(1, 'a'), (2, 'b'), (0, 'c')]

# 2. islice on a dict (cannot do d[1:3] directly!)
d = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
print(list(islice(d, 1, 3)))                                # ['b', 'c']

# 3. dropwhile vs takewhile vs filter on [-1, 0, 1, 2, -2]
nums = [-1, 0, 1, 2, -2]
print("dropwhile:", list(dropwhile(lambda x: x < 1, nums))) # [1, 2, -2] (keeps -2!)
print("takewhile:", list(takewhile(lambda x: x < 1, nums))) # [-1, 0]    (stops at 1!)
print("filter:   ", list(filter(lambda x: x < 1, nums)))    # [-1, 0, -2]
print("filterfalse:", list(filterfalse(lambda x: x < 1, nums)))  # [1, 2]

# 4. compress + cycle (pick every 3rd number)
print(list(compress(range(1, 10), cycle([False, False, True])))) # [3, 6, 9]

# 5. groupby (input sorted by category!)
things = [("animal", "bear"), ("animal", "duck"), ("plant", "cactus")]
for key, group in groupby(things, key=lambda x: x[0]):
    print(key, "->", [item[1] for item in group])
# animal -> ['bear', 'duck']
# plant -> ['cactus']

# 6. accumulate & combinatorics
print(list(accumulate([1, 2, 3, 4])))                       # [1, 3, 6, 10]
print(list(product([1, 2], ['a', 'b'])))                    # [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]
print(list(permutations('abc', 2)))                         # 6 ordered pairs
print(list(combinations('abc', 2)))                         # [('a', 'b'), ('a', 'c'), ('b', 'c')]
print(list(combinations_with_replacement('ab', 2)))         # [('a', 'a'), ('a', 'b'), ('b', 'b')]
```

---

## 11. Advanced `itertools`: The Grouper Idiom
*Source: `11 Itertools advanced.ipynb`*

### In Simple Words
Suppose you want to split a list `[1, 2, 3, 4, 5, 6]` into chunks of size `n` -> `[(1, 2), (3, 4), (5, 6)]` **without copying slices into memory**. Python has a famous, super-fast 2-line idiom:
```python
def grouper(inputs, n):
    iters = [iter(inputs)] * n
    return zip(*iters)
```

### How Does This Magic Work at the Memory Level?
1. `iter(inputs)` creates **ONE** iterator object in memory (say at address `0xABC`).
2. `[iter(inputs)] * n` does **NOT** create `n` separate iterators — multiplying a list repeats **references to the exact same iterator object** `n` times! (`iter_1 is iter_2` is **`True`**).
3. `zip(*iters)` unpacks those `n` references as arguments to `zip(it, it, ..., it)`.
4. Every time `zip` builds one tuple, it calls `next()` on reference 1 (gets `1`), then `next()` on reference 2 — which is the **same iterator** so it advances and gets `2`! Next call gets `(3, 4)`, then `(5, 6)`.

### What If Length Is Not Divisible by `n`?
- `zip(*iters)` silently **drops leftover elements** (e.g., grouping 10 items in chunks of 4 drops `9` and `10`).
- **Fix:** Replace `zip` with **`itertools.zip_longest(*iters, fillvalue=None)`**!

### Simple Example
```python
from itertools import zip_longest

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Proving both references point to the exact same iterator
it1, it2 = [iter(nums)] * 2
print("Same object in memory?", it1 is it2)       # True

def grouper_drop(inputs, n):
    iters = [iter(inputs)] * n
    return zip(*iters)

def grouper_keep(inputs, n, fillvalue=None):
    iters = [iter(inputs)] * n
    return zip_longest(*iters, fillvalue=fillvalue)

print(list(grouper_drop(nums, 4)))  # [(1, 2, 3, 4), (5, 6, 7, 8)]  <- 9, 10 lost!
print(list(grouper_keep(nums, 4)))  # [(1, 2, 3, 4), (5, 6, 7, 8), (9, 10, None, None)]
```

---

## 12. Mutability & Python's Memory Model
*Source: `12 The Mutability.ipynb` (including all 10 memory-block diagrams)*

### In Simple Words
In Python, variables are **NOT storage boxes** that hold values — variables are **name tags (references/pointers)** attached to objects living in memory.
- **Assignment (`b = a`) NEVER copies an object.** It simply sticks a second name tag (`b`) onto the **same object in memory** (`a is b` is always `True` right after `b = a`).
- **Immutable objects** (`int`, `float`, `bool`, `str`, `tuple`, `frozenset`, `bytes`) **cannot be changed in-place**. When you do `a = 20` after `a = 10; b = a`, Python leaves the `10` block untouched (so `b` is still `10`) and points `a` to a **brand-new** memory block holding `20`.
- **Mutable objects** (`list`, `dict`, `set`, `bytearray`) **CAN be changed in-place**. If `b_list = a_list`, both tags point to the **same list object**. Calling `a_list.append(6)` modifies that single block — so **`b_list` ALSO sees `6`**!
- By contrast, writing two separate literals `a_list = [1, 2, 3]` and `b_list = [1, 2, 3]` creates **two separate list containers** in memory (modifying `a_list` won't affect `b_list`), even though the slots inside both lists point to the same shared immutable integers `1`, `2`, `3`.

### Tricky CPython Optimizations ("Why is `a is b` True sometimes and False other times?")
1. **Small Integer Caching (`-5` to `256`):** CPython pre-allocates integers from `-5` to `256` at startup for speed.
   - `a = 34; b = 34` -> `a is b` is **`True`** (shared cached object).
   - `a = 300; b = 300` (in separate statements/cells) -> `a is b` is **`False`** (two distinct objects in memory!).
2. **String Interning:** Short identifier-like strings (letters/digits/underscores, like `'sdg'`) are often interned (shared) by Python -> `is` is `True`. Strings containing special characters (`'#dfs'`) or coming from runtime `input()` are generally **NOT** interned -> `is` is `False`.

### Simple Example
```python
# 1. Immutable rebinding (id changes, b unaffected)
a = 10
b = a
print(id(a) == id(b))   # True
a = 20
print(a, b, id(a) == id(b))  # 20 10 False

# 2. Mutable aliasing (same id, both see mutation!)
list_1 = [1, 2, 3]
list_2 = list_1         # Alias, NOT a copy
list_1.append(4)
print("list_2:", list_2)  # [1, 2, 3, 4]  <-- Changed too!

# 3. Separate mutable objects (independent containers, shared immutable elements)
x_list = [1, 2, 3]
y_list = [1, 2, 3]
print(x_list is y_list)          # False (different list objects)
print(x_list[0] is y_list[0])    # True  (both point to cached int 1)

# 4. Small int cache & string interning gotcha
a_list = [34, 'sdg', '#dfs', 257]
b_list = [34, 'sdg', '#dfs', 257]
print(a_list[0] is b_list[0])    # True  (34 is in -5..256 cache)
print(a_list[1] is b_list[1])    # True  ('sdg' is interned)
print(a_list[2] is b_list[2])    # False ('#dfs' has special char)
print(a_list[3] is b_list[3])    # False (257 is outside small-int cache)
```

> **Pro Tip from Notebook 12:** Whenever a reference/mutability question looks confusing, **draw boxes (memory objects) and arrows (variable names)** — the answer becomes instantly obvious!

---

## 13. Functions, Arguments & Lambdas
*Source: `13 Functions.ipynb`*

### In Simple Words
A **function** is a named, reusable block of code that does one specific job.
- **Built-in functions** come ready-made with Python (`print()`, `input()`, `len()`, `type()`, `int()`, `float()`, `bool()`).
- **User-defined functions** are created with `def`.
- Python does **not** require declaring a return type; a function can return anything — and if it has no `return` statement, it **automatically returns `None`**.

### The 5 Types of Function Arguments
1. **Required (Positional) Arguments:** Must be provided in order; omitting them raises `TypeError`.
2. **Keyword Arguments:** Passed by name (`func(second=2, first=1)`), so order doesn't matter.
   - **Rule:** Positional arguments **MUST** come before keyword arguments (`func(first=1, 2)` is a `SyntaxError`!).
3. **Default Arguments:** Given a fallback value at definition time (`def f(a, b=2):`).
   - **Rule:** Non-default parameters **MUST** come before default parameters.
4. **`*args` (Variable Positional Arguments):** Packs any extra positional arguments into a **`tuple`**.
5. **`**kwargs` (Variable Keyword Arguments):** Packs any extra keyword arguments into a **`dict`**.

### Lambda Expressions (Anonymous Functions)
- Compact, one-line unnamed function: `lambda parameters: single_expression`.
- Restricted to a **single expression** (no statements like `if:` blocks or `for` loops; ternary `a if cond else b` is allowed).
- Best used inline when passing a tiny throwaway callback (like `sort(key=...)`, `map()`, `filter()`).

### Simple Example
```python
# 1. Implicit None return
def greet_only(name):
    print(f"Hi {name}")

result = greet_only("Mohit")
print("Returned:", result)  # Returned: None

# 2. Required + Default + *args + **kwargs
def order_summary(customer, currency="USD", *items, **extras):
    print(f"Customer: {customer} ({currency})")
    print("Items (tuple):", items)
    print("Extras (dict):", extras)

order_summary("Alice", "INR", "Book", "Pen", gift_wrap=True, priority="High")

# 3. Lambda expression as a sorting key
pairs = [(3, "three"), (1, "one"), (2, "two")]
pairs.sort(key=lambda pair: pair[0])
print(pairs)                # [(1, 'one'), (2, 'two'), (3, 'three')]
```

---

## 14. Modules, Imports & Circular Imports
*Source: `14 the modules.ipynb` + `the_modules/` (`app.py`, `fibo.py`, `a.py`, `b.py`, `sys.py`, `circular_problem_*.py`, `circular_solution_*.py`)*

### In Simple Words
A **module** is simply any Python file ending in `.py` containing reusable functions, classes, and variables.
- Inside a module, `__name__` holds the module's name as a string (or `"__main__"` when run directly as a script).
- Each module has its own **private global symbol table** (namespace).
- Top-level statements in a module execute **only once** — the very first time the module is imported in a session (Python caches imported modules in `sys.modules`).

### The 4 Import Styles & How They Affect Your Symbol Table
| Import Syntax | What Enters Your Symbol Table? | Effect / Best Practice |
|---|---|---|
| `import fibo` | Only the module name `fibo` | Access via `fibo.fib(10)`. Clean & explicit. Mutating `fibo.x` modifies `fibo`'s namespace. |
| `from fibo import fib, fib2` | Directly enters `fib` and `fib2` (`fibo` is NOT defined!) | Convenient for frequently used names; rebinding `fib = ...` locally does NOT change `fibo.fib`. |
| `from fibo import *` | All names **except** those starting with `_` | **Avoid in production!** Pollutes namespace & can silently overwrite existing names. |
| `import fibo as f` | Module bound to alias `f` | Great for shortening long module names (`import numpy as np`). |

### Executing a Module as a Script (`if __name__ == "__main__":`)
When you run `python fibo.py 50` from the terminal, Python sets `__name__ = "__main__"`. When another file writes `import fibo`, `__name__` is `"fibo"`. Wrapping script entry-point code inside `if __name__ == "__main__":` lets the same file act as **both** a reusable library module and a runnable CLI script!

### The Circular Import Problem (Deadlock!) & How to Fix It
**The Problem (`circular_problem_a.py` <-> `circular_problem_b.py`):**
- `circular_problem_a.py` starts with `import circular_problem_b` at the top, defines `display_text_a()`, then calls `circular_problem_b.display_text_b()`.
- While importing `circular_problem_b`, Python executes `import circular_problem_a` at its top, then immediately tries to call `circular_problem_a.display_text_a()` — **CRASH (`AttributeError`)** because `circular_problem_a` paused at line 1 and hasn't defined `display_text_a()` yet!

**The Solutions:**
1. **Best Fix (Architecture):** **Avoid circular imports** by refactoring shared logic into a **3rd helper module** (`common.py`) that both `a.py` and `b.py` import cleanly. Circular imports usually signal unclear module responsibilities.
2. **Deferred/Local Import + `__main__` Guard (`circular_solution_a.py` & `circular_solution_b.py`):** Move `import` inside the function so top-level definitions finish loading first!

```python
# circular_solution_a.py
def display_text_a(msg):
    print(msg)

def call_b():
    import circular_solution_b    # Deferred import: runs only when called!
    circular_solution_b.display_text_b("Hello b! I just imported you")

if __name__ == "__main__":        # Prevents auto-running when imported by b
    call_b()
```

### The Module Search Path (`sys.path`)
When you write `import spam`, Python searches in this exact order:
1. **Built-in modules** compiled into Python (e.g., `sys`, `builtins`).
2. **Directory of the running script** (or current working directory).
3. Directories listed in the **`PYTHONPATH`** environment variable.
4. **Installation-dependent defaults** (standard library + `site-packages`).

> **Shadowing Pitfall (`the_modules/sys.py`):** Because the script directory is searched *before* the standard library, naming your own file `random.py` or `json.py` will **shadow** Python's standard library module and break imports! (Built-in C modules like `sys` take precedence over local `sys.py`, which is even more confusing if you expect your local `sys.py` to load.)

---

## 15. Packages & `__all__`
*Source: `15 The packages.ipynb` + `the_packages/` (`package_a/`, `package_b/`)*

### In Simple Words
If a **module** is a single `.py` file, a **package** is a **folder (directory) of modules** (and nested subpackages) organized together.
- Traditionally, a folder becomes a Python package by placing an **`__init__.py`** file inside it (often left empty, or used to expose public APIs / run package setup).
- Example structure from `the_packages/`:
  ```text
  the_packages/
  ├── package_a/
  │   ├── __init__.py
  │   ├── a.py
  │   ├── c.py
  │   ├── sub_package_a/
  │   │   ├── __init__.py
  │   │   └── sub_module_a.py
  │   └── sub_package_b/
  │       ├── __init__.py
  │       └── sub_module_b.py
  └── package_b/
      ├── __init__.py       # contains: __all__ = ['b']
      └── b.py
  ```

### How `from package import *` Works with `__all__`
- Unlike a module, `from package_b import *` does **NOT** automatically import every `.py` file inside the folder (scanning the filesystem could be slow and unsafe).
- **If `__init__.py` defines `__all__ = ['b']`:** Python imports exactly the submodules listed in `__all__`.
- **If `__all__` is NOT defined:** Python only brings in names defined in `__init__.py` plus submodules that were **already explicitly imported** earlier in the current Python session.

### Simple Example
```python
# Inside package_b/__init__.py:
# __all__ = ['b']

# Inside package_b/b.py:
# def display():
#     print("I am imported from package_b.b")

# Inside another script:
import sys
sys.path.append("/path/to/the_packages")

from package_b import *     # Works because 'b' is listed in package_b/__init__.py's __all__!
b.display()                 # Output: I am imported from package_b.b

# Explicit dotted import from a subpackage (preferred in real projects!):
from package_a.sub_package_b import sub_module_b
```

---

## 16. Errors and Exceptions
*Source: `16 errors and execptions.ipynb`*

### In Simple Words
Python has two categories of errors:
1. **Syntax Errors (Parsing Errors):** You broke Python's grammar rules (e.g., missing colon `while True print('hi')`). Python stops **before running a single line** and shows a `^` arrow pointing near the mistake.
2. **Exceptions (Runtime Errors):** Your grammar is valid, but something goes wrong **while the code runs** (e.g., `1 / 0` -> `ZeroDivisionError`, `'2' + 2` -> `TypeError`, undefined variable -> `NameError`). Unlike syntax errors, exceptions **can be caught and handled gracefully**!

### How `try ... except ... else ... finally` Works
1. Python executes the `try` block.
2. **No error:** Skips all `except` blocks (runs optional `else` if present), then runs `finally`.
3. **Error occurs:** Immediately jumps out of `try` and checks `except` blocks **from top to bottom**, executing the **first matching** block. Always place **specific exceptions** (`ValueError`, `ZeroDivisionError`) **before** generic `Exception`.
4. **Exception details:** Capture the exception object with `except ValueError as err:`. Every built-in exception stores its arguments in `err.args` and overrides `__str__()` for readable printing.
5. **Raising & Re-raising:**
   - `raise NameError("HiThere")` manually triggers an exception.
   - A bare `raise` inside an `except` block **re-raises the exact active exception** (great for logging an error while letting callers handle it).
6. **`finally` Guarantee:** The `finally` block **ALWAYS runs** before leaving `try` — whether an exception happened, didn't happen, was unhandled, or even if `try` executed `return`, `break`, or `continue`!

### Famous Interview Trap from Notebook 16 (`return` inside `finally`)
If a `finally` block has a `return` statement, **it overrides the `return` from `try`** (proven via `dis.dis(bool_return)` in the notebook!):

### Simple Example
```python
# 1. Handling multiple exceptions & inspecting .args
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError as err:
        print("Math error:", err, "| args:", err.args)
    except TypeError as err:
        print("Type error:", err)
    finally:
        print("Cleanup always runs!")

divide(10, 0)
# Output:
# Math error: division by zero | args: ('division by zero',)
# Cleanup always runs!

# 2. The finally return override trap!
def bool_return():
    try:
        print("Inside try")
        return True          # Evaluated, then paused while finally executes...
    finally:
        return False         # OVERRIDES the try return value!

print("Result:", bool_return())
# Output:
# Inside try
# Result: False
```

---

# Part III: Advanced Python, Internals & Practice Tasks (Notebooks 17–22)

## 17. The `collections` Module
*Source: `17 Collections.ipynb` (including all 3 embedded documentation images)*

### In Simple Words
Python's built-in `list`, `tuple`, `dict`, and `set` handle 80% of daily tasks, while the **`collections` module** gives you **specialized, super-fast containers** for the remaining 20% — like counting frequencies, building fast queues, layering configs, auto-initializing dicts, or creating lightweight record classes.

### 1. `ChainMap` — Layering Multiple Dictionaries Without Merging
- **Simple idea:** Stacks multiple dicts on top of each other like transparent sheets.
- **Lookup rule:** Searches dicts **from first to last** and returns the first match.
- **Write/Update/Delete rule:** By default, changes **only affect the FIRST dictionary** (`maps[0]`)! To modify a deeper dict, either edit `cm.maps[1][key]` or subclass `ChainMap` (e.g., `DeepChainMap` overriding `__setitem__` and `__delitem__`).
- **Key attributes/methods:** `.maps`, `.new_child(m)` (adds a new top layer), `.parents` (all layers except the top one).
- **Classic real-world use case:** Config precedence -> `ChainMap(cli_args, os.environ, defaults)`.

### 2. `Counter` — Instant Frequency Counter (`dict` Subclass)
- **Simple idea:** Counts how many times each hashable item appears (`key -> count`).
- **Missing keys:** Returns **`0`** instead of raising `KeyError`!
- **Key methods:**
  - `.most_common(n)`: top `n` frequent `(item, count)` pairs.
  - `.elements()`: iterator repeating each item by its count (**ignores counts `<= 0`**).
  - `.subtract(other)`: subtracts counts (keeps zero/negative counts).
  - `.update(other)`: **adds** counts (unlike `dict.update()` which overwrites!). `fromkeys()` is intentionally not implemented.
- **Multiset operators** (output keeps **only positive counts**): `c + d` (add), `c - d` (subtract), `c & d` (intersection `min`), `c | d` (union `max`).

### 3. `deque` ("Deck" — Double-Ended Queue)
- **Simple idea:** A fast, thread-safe queue where adding/removing at **BOTH ends** takes **`O(1)`** time (whereas `list.insert(0, x)` or `list.pop(0)` takes slow `O(n)` time!).
- **Trade-off:** Fast `O(1)` at ends (`d[0]`, `d[-1]`), slower `O(n)` in the middle (for random middle access, use `list`).
- **`maxlen` parameter:** Creates a fixed-size sliding window — when full, adding to one end automatically drops from the opposite end!
- **Key methods:** `append`, `appendleft`, `pop`, `popleft`, `extend`, `extendleft` (*note: reverses the iterable's order!*), `rotate(n)` (positive rotates right, negative rotates left), `clear`, `reverse`, `count`, `index`, `insert`.

### 4. `defaultdict` — Dictionary With Auto-Created Default Values
- **Simple idea:** Never write `if key not in d: d[key] = []` again! Pass a **`default_factory`** callable (`list`, `int`, `set`, or a `lambda`) and `defaultdict` automatically creates a default value via `__missing__(key)` whenever `d[key]` is accessed for a missing key.
- **Important nuance:** `__missing__` is triggered ONLY by **`d[key]` (`__getitem__`)**, **NOT by `d.get(key)`** (which still returns `None`)! If `default_factory` is `None`, it raises `KeyError` like a normal `dict`.

### 5. `namedtuple` — Readable, Lightweight Immutable Records
- **Simple idea:** A regular `tuple` where every slot also has a **human-readable field name**, so you can write `student.name` instead of cryptic `student[0]` — while keeping tuple speed and low memory!
- **Field naming rules:** Valid Python identifiers, no leading `_`, no keywords (pass `rename=True` to auto-fix invalid/duplicate field names to `_1`, `_3`, etc.).
- **Helper methods:** `_make(iterable)` (build from a list/sequence), `_asdict()` (convert to dict), `_replace(**kwargs)` (returns a **new** namedtuple with updated fields; original stays immutable!).

### 6. `OrderedDict` vs. Built-in `dict` (Python 3.7+)
Since Python 3.7 guaranteed insertion order for regular `dict`, when do you still need `OrderedDict`?
- **Frequent reordering (`LRU Cache`):** `OrderedDict` uses a doubly linked list internally and provides **`move_to_end(key, last=True/False)`** in `O(1)`.
- **Flexible popping:** **`popitem(last=True)`** (LIFO) or **`popitem(last=False)`** (FIFO) — regular `dict.popitem()` has no `last` parameter.
- **Order-sensitive equality:** `OrderedDict([('a', 1), ('b', 2)]) == OrderedDict([('b', 2), ('a', 1)])` is **`False`**, whereas for plain `dict` it is **`True`**!

### 7. `UserDict`, `UserList`, `UserString`
- Thin Python wrapper classes around `dict`, `list`, and `str` that make subclassing built-in types cleaner and safer (avoiding C-level shortcut surprises when overriding methods like `__setitem__`).

### Simple Example
```python
from collections import ChainMap, Counter, deque, defaultdict, namedtuple, OrderedDict

# 1. ChainMap: layered config lookup (writes hit top layer only)
defaults = {"color": "red", "user": "guest"}
env_vars = {"color": "white"}
cli_args = {"user": "mohit"}
cfg = ChainMap(cli_args, env_vars, defaults)
print(cfg["user"], cfg["color"])         # mohit white

# 2. Counter: frequency & multiset math
cnt = Counter("abracadabra")
print(cnt.most_common(2))                # [('a', 5), ('b', 2)]
print(Counter(a=3, b=1) - Counter(a=1, b=2))  # Counter({'a': 2}) (positives only!)

# 3. deque: O(1) ends + sliding window with maxlen + rotate
dq = deque([1, 2, 3], maxlen=3)
dq.append(4)                             # Automatically drops 1 from the left!
print(list(dq))                          # [2, 3, 4]
dq.rotate(1)                             # Right rotate
print(list(dq))                          # [4, 2, 3]

# 4. defaultdict: grouping & counting cleanly
groups = defaultdict(list)
for color, val in [("yellow", 1), ("blue", 2), ("yellow", 3)]:
    groups[color].append(val)
print(dict(groups))                      # {'yellow': [1, 3], 'blue': [2]}

# 5. namedtuple: self-documenting immutable object
Point = namedtuple("Point", ["x", "y"])
p1 = Point._make([10, 20])
p2 = p1._replace(x=99)
print(p1, "->", p2)                      # Point(x=10, y=20) -> Point(x=99, y=20)

# 6. OrderedDict: order-sensitive equality + move_to_end
od1 = OrderedDict([("a", 1), ("b", 2)])
od2 = OrderedDict([("b", 2), ("a", 1)])
print("OrderedDict equal?", od1 == od2)  # False (dict would say True!)
od1.move_to_end("a")                     # Moves 'a' to the right end
print(list(od1.keys()))                  # ['b', 'a']
```

---

## 18. Object-Oriented Programming (OOP)
*Source: `18 OOP.ipynb` (including embedded Private Variables / Name Mangling diagrams)*

### In Simple Words
**OOP** is a way of organizing code by bundling **data (attributes)** and **actions (methods)** together into blueprints called **Classes**, and stamping out real individual items called **Objects (instances)** from those blueprints.
- **Class** = Blueprint of a house (or an `Employee` template).
- **Object / Instance** = An actual house built from the blueprint (`emp_1`, `emp_2`).

### Core OOP Pillars & Python Mechanics Covered in Notebook 18

#### 1. `__init__` and `self`
- `__init__(self, ...)` runs automatically right after an instance is created to set up its initial state.
- **`self`** is simply a convention (not a keyword!) for the **first parameter** of an instance method, representing the object calling the method.
- Under the hood, calling **`emp_1.full_name()`** is automatically translated by Python into **`Employee.full_name(emp_1)`**!
- Instance attributes can technically be attached dynamically (`x.ok = 12`), but doing so outside `__init__` makes objects inconsistent and hard to maintain.

#### 2. Class Variables vs. Instance Variables (The #1 Python OOP Gotcha!)
- **Instance variables (`self.name`):** Live in **`instance.__dict__`** — unique to each object.
- **Class variables (`raise_amount = 1.04`):** Live in **`Class.__dict__`** — shared across all instances.
- **Attribute Lookup Order:** Python checks **`instance.__dict__` FIRST**, then **`Class.__dict__`**, then **base classes**.
- **CRITICAL MUTATION vs. ASSIGNMENT RULE (Notebook 18 `YoungTalent` example):**
  - **Mutating** a mutable class variable (`self.abilities.append("web")`) mutates the **single shared list on the class** — affecting **EVERY instance**!
  - **Assigning** (`self.power = 5000` or `emp_1.raise_amount = 1.05`) creates a **new entry in `self.__dict__`**, overriding it for **that instance only** without touching the class or other instances!

#### 3. Instance Methods vs. `@classmethod` vs. `@staticmethod`
| Method Type | Decorator | First Parameter | Can Access | Typical Use Case |
|---|---|---|---|---|
| **Instance Method** | None | `self` (the object) | Instance state + Class state | Normal object behavior (`apply_raise()`) |
| **Class Method** | `@classmethod` | `cls` (the class) | Class state only (not individual `self`) | Updating class-wide settings (`set_raise_amount`) or **Alternative Constructors** (`Employee.from_string("Tom-Cat-50000")`) |
| **Static Method** | `@staticmethod` | None | Neither `self` nor `cls` | Logical helper utility grouped inside the class (`Employee.is_weekend(date)`) |

#### 4. Inheritance, `super()`, Multiple Inheritance & MRO
- **Single Inheritance:** `class Developer(Employee):` inherits all attributes/methods and can override them. Use **`super().__init__(...)`** to delegate cleanly to the parent class without hardcoding the parent's name.
- **Type Checks:**
  - `isinstance(dev_1, Employee)` -> `True` (checks instance against class or subclass).
  - `issubclass(Developer, Employee)` -> `True` (checks class hierarchy; `issubclass(bool, int)` is also `True`!).
- **Multiple Inheritance & Diamond Problem:** `class D(B, C):` where both `B` and `C` inherit from `A`. Python resolves method lookup dynamically using **MRO (Method Resolution Order — C3 Linearization)** so each ancestor is visited in a consistent order (inspectable via `D.__mro__`).

#### 5. Private Variables & Name Mangling *(from embedded images in Notebook 18)*
- Python has **no strictly enforced private variables** (philosophy: *"we are all consenting adults"*).
- **Single leading underscore (`_var`):** Convention meaning *"internal/non-public API — don't touch directly."*
- **Double leading underscore (`__var`, at most 1 trailing underscore):** Triggers **Name Mangling** — Python automatically renames `__var` inside `class Mapping` to **`_Mapping__var`**.
  - **Purpose:** Prevents **accidental name clashes** when a subclass overrides a method/attribute with the same name (e.g., `Mapping.__update = update` stays safe even when `MappingSubclass` overrides `update()` with a different signature!).
  - It is NOT encryption — you can still access `obj._Mapping__update` in a debugger.

#### 6. Special / Dunder ("Double Underscore") / Magic Methods
- **`__repr__(self)`:** Unambiguous developer-facing representation for debugging/logging (ideally valid Python code to recreate the object). Also serves as the fallback if `__str__` is missing!
- **`__str__(self)`:** Friendly, human-readable output used by `print(obj)` and `str(obj)`.
- **Operator Overloading (`__add__`, etc.):** `1 + 2` actually runs `int.__add__(1, 2)`. Defining `__add__(self, other)` on `Employee` lets you write `emp_1 + emp_2` to sum their salaries!

#### 7. Property Decorators (`@property`, `@x.setter`, `@x.deleter`)
- Lets you turn a method into a **managed attribute** — callers read `emp.email` or set `emp.full_name = "Tom Cat"` using simple dot notation (no `()`), while your getter/setter/deleter code runs behind the scenes!

### Complete Clean OOP Example Combining All Concepts
```python
import datetime

class Employee:
    num_of_emps = 0
    raise_amount = 1.04

    def __init__(self, first, last, salary):
        self.first = first
        self.last = last
        self.salary = salary
        self.__internal_id = Employee.num_of_emps + 1   # Name-mangled -> _Employee__internal_id
        Employee.num_of_emps += 1

    # Property: Getter, Setter, Deleter
    @property
    def email(self):
        return f"{self.first}.{self.last}@company.com"

    @property
    def full_name(self):
        return f"{self.first} {self.last}"

    @full_name.setter
    def full_name(self, name):
        self.first, self.last = name.split(" ")

    @full_name.deleter
    def full_name(self):
        print("Deleting employee name!")
        self.first = None
        self.last = None

    # Class method as alternative constructor
    @classmethod
    def from_string(cls, emp_str):
        first, last, sal = emp_str.split("-")
        return cls(first, last, int(sal))

    # Static utility method
    @staticmethod
    def is_weekend(day):
        return day.weekday() in (5, 6)

    # Dunder methods
    def __repr__(self):
        return f"Employee('{self.first}', '{self.last}', {self.salary})"

    def __str__(self):
        return f"{self.full_name} ({self.email})"

    def __add__(self, other):
        return self.salary + other.salary


class Developer(Employee):
    def __init__(self, first, last, salary, lang):
        super().__init__(first, last, salary)
        self.lang = lang


e1 = Employee.from_string("Tom-Cat-50000")
e2 = Developer("Jerry", "Mouse", 60000, "Python")

print(e1)                                # Tom Cat (Tom.Cat@company.com)
print("Total salary:", e1 + e2)          # 110000
e1.full_name = "Spike Bulldog"           # Triggers setter
print(e1.email)                          # Spike.Bulldog@company.com (auto-updated!)
print(Employee.is_weekend(datetime.date(2026, 12, 12)))  # True (Saturday)
print(isinstance(e2, Employee), issubclass(Developer, Employee))  # True True
```

---

## 19. Understanding Python Bytecode
*Source: `19 Understanding python bytecode.ipynb` (and `dis.dis()` in Notebook 16)*

### In Simple Words
People often say *"Python is interpreted,"* which is slightly simplified. Behind the scenes, Python actually runs a **two-step pipeline**:
1. **Compile Step:** Python reads your `.py` source code -> parses it into an Abstract Syntax Tree (AST) -> compiles it into low-level, platform-independent **Bytecode** (cached as `.pyc` files inside `__pycache__/`).
2. **Execute Step:** The **Python Virtual Machine (PVM)** — a stack-based execution loop — steps through each bytecode instruction one by one.

You can peek directly inside any function's compiled bytecode using Python's built-in **`dis` (disassembler)** module!

### Simple Example
```python
import dis

def myfunc(alist):
    return len(alist)

dis.dis(myfunc)
```
**Output (Conceptual CPython Bytecode):**
```text
  2           0 LOAD_GLOBAL              0 (len)      # Look up 'len' in globals/builtins
              2 LOAD_FAST                0 (alist)    # Fast array lookup for local variable
              4 CALL_FUNCTION            1            # Call len() with 1 argument
              6 RETURN_VALUE                          # Return result from top of stack
```

> **Why Does Bytecode Matter in Real Life & Interviews?**
> - Notice `LOAD_FAST` (local variable lookup in a fixed C array — blazingly fast) vs `LOAD_GLOBAL` (dictionary hash lookup — slower!). That's why code inside a function runs faster than top-level global scripts!
> - Using `dis.dis()`, you can prove *why* subtle behaviors happen — such as why `finally: return False` in Notebook 16 overrides a `try: return ...` statement, or why list comprehensions outperform manual `.append()` loops.

---

## 20. Decorators
*Source: `20 Decorators.ipynb`*

### In Simple Words
Think of a **gift wrapper**: you put wrapping paper around a gift box to make it look nicer or add a ribbon — **without opening or changing the gift inside**.
In Python, a **Decorator** is a function that **wraps another function (or class)** to add extra behavior *before* or *after* it runs (like logging, timing, authentication, caching, or uppercasing output) **without modifying the original function's code**.

### The 2 Python Features That Make Decorators Possible
1. **Functions are First-Class Objects:** You can assign a function to a variable, pass it as an argument, and return it from another function.
2. **Nested Functions & Closures:** You can define an inner `wrapper` function inside an outer decorator function, and `wrapper` remembers (`captures`) the original `func` even after the outer decorator finishes!

### Essential Decorator Mechanics
1. **`@decorator` Syntax:**
   Writing `@uppercase` above `def greet():` is **100% identical** to writing `greet = uppercase(greet)` right after `def greet():`.
2. **Stacking Multiple Decorators (Bottom-to-Top Order!):**
   ```python
   @emphasis
   @strong
   def greet():
       return "Hello!"
   ```
   Python applies the **closest (bottom) decorator first**, then the top one:
   `greet = emphasis(strong(greet))` -> returns `'<em><strong>Hello!</strong></em>'`.
   *(Note: Notebook 20's output confirms `'<em><strong>Hello!</strong></em>'`, proving `strong` wrapped `greet` first and `emphasis` wrapped the result — so the true equivalent expression is `emphasis(strong(greet))`!)*
3. **Supporting Any Function Arguments (`*args, **kwargs`):**
   Always define `def wrapper(*args, **kwargs):` and forward `func(*args, **kwargs)` so your decorator works on functions with any number of positional or keyword arguments.
4. **Writing Debuggable Decorators (`@functools.wraps(func)`):**
   Without `@functools.wraps(func)`, replacing `greet` with `wrapper` **erases** `greet.__name__` (becomes `'wrapper'`) and `greet.__doc__` (becomes `wrapper`'s docstring or `None`), breaking debuggers, logs, and documentation generators. Adding `@functools.wraps(func)` copies the original metadata onto `wrapper`!

### Simple Example: A Production-Ready Tracing Decorator
```python
import functools

def trace(func):
    @functools.wraps(func)                 # Preserves __name__ and __doc__!
    def wrapper(*args, **kwargs):          # Accepts ANY arguments
        print(f"TRACE: calling {func.__name__}() with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"TRACE: {func.__name__}() returned {result!r}")
        return result
    return wrapper

@trace
def say(name, line):
    """Format a character's dialogue line."""
    return f"{name}: {line}"

print(say("Jane", "Hello, World"))
print("Function name:", say.__name__)      # 'say' (NOT 'wrapper'!)
print("Docstring:", say.__doc__)           # 'Format a character's dialogue line.'
```
**Output:**
```text
TRACE: calling say() with args=('Jane', 'Hello, World'), kwargs={}
TRACE: say() returned 'Jane: Hello, World'
Jane: Hello, World
Function name: say
Docstring: Format a character's dialogue line.
```

---

## 21. Scope, Namespaces & The LEGB Rule
*Source: `21 Scope _ Namespaces.ipynb`*

### In Simple Words
- A **Namespace** is like a **contact list (dictionary)** mapping variable names to objects (`locals()`, `globals()`). Because each module, class, and function has its own namespace, you can name two functions `save()` in two different modules or classes and they will **never collide**!
- A **Scope** is the **region of code** where a particular namespace is directly accessible.

### The LEGB Rule (Name Lookup Order)
Whenever you reference a variable name `x`, Python searches namespaces in this exact **L -> E -> G -> B** order and stops at the first match:
1. **L — Local:** Inside the current function (created when the function is called).
2. **E — Enclosing:** Inside any outer (enclosing) functions when functions are nested.
3. **G — Global:** At the top level of the current module/script.
4. **B — Built-in:** Python's pre-loaded names (`len`, `print`, `int`, `True`, `Exception`, etc.).
*(If not found in any of the 4 -> raises `NameError`!)*

### Modifying Outer Variables: `global` vs. `nonlocal`
By default, **assigning** to a variable inside a function (`x = "c"`) creates a **brand-new Local variable** — it does NOT modify an enclosing or global variable with the same name!
- **`nonlocal x`**: Tells Python *"do not create a local `x` — rebind `x` in the nearest **Enclosing** function scope!"* (Cannot target a global variable.)
- **`global x`**: Tells Python *"rebind `x` in the **Global** module scope!"* (Skips enclosing scopes completely.)

### Simple Example: Side-by-Side Comparison *(Directly from Notebook 21)*
```python
# Case 1: Default (Local shadowing only)
x = "a"
def outer():
    x = "b"
    def inner():
        x = "c"
        print("inner:", x)
    inner()
    print("outer:", x)
outer()
print("global:", x)
# Output: inner: c | outer: b | global: a

# Case 2: Using nonlocal (modifies enclosing 'outer', leaves global untouched)
x = "a"
def outer():
    x = "b"
    def inner():
        nonlocal x
        x = "c"
        print("inner:", x)
    inner()
    print("outer:", x)
outer()
print("global:", x)
# Output: inner: c | outer: c | global: a

# Case 3: Using global (modifies module global, leaves enclosing 'outer' untouched!)
x = "a"
def outer():
    x = "b"
    def inner():
        global x
        x = "c"
        print("inner:", x)
    inner()
    print("outer:", x)
outer()
print("global:", x)
# Output: inner: c | outer: b | global: c
```

---

## 22. Task Sheet Solutions & Architecture Guide
*Source: `task_sheet.ipynb`*

Notebook 22 (`task_sheet.ipynb`) is a hands-on assignment sheet designed to take every concept from Notebooks 01–21 from **naive script -> functions -> OOP classes -> data structures -> algorithms -> a full banking system**. Here is a clear breakdown and reference solution for every task in the sheet!

### Task 1 & 2: Calculator & Student Exam Result (Evolution: Script -> Function -> Class)
```python
# Task 1: OOP Calculator with exception safety
class Calculator:
    def calculate(self, a, b, op):
        ops = {
            "+": lambda x, y: x + y,
            "-": lambda x, y: x - y,
            "*": lambda x, y: x * y,
            "/": lambda x, y: x / y,
        }
        if op not in ops:
            raise ValueError(f"Unsupported operator: {op}")
        return ops[op](a, b)

# Task 2: Student Result (5 subjects, pass mark >= 23 out of 70 each)
class StudentResult:
    PASS_MARK = 23
    MAX_MARK = 70

    def __init__(self, name, marks):
        if len(marks) != 5 or any(not (0 <= m <= self.MAX_MARK) for m in marks):
            raise ValueError("Provide 5 valid marks between 0 and 70.")
        self.name = name
        self.marks = marks

    @property
    def passed(self):
        return all(m >= self.PASS_MARK for m in self.marks)

    @property
    def percentage(self):
        return round((sum(self.marks) / (5 * self.MAX_MARK)) * 100, 2)

s = StudentResult("Mohit", [55, 62, 48, 30, 67])
print(f"{s.name}: {'PASS' if s.passed else 'FAIL'} ({s.percentage}%)")
```

### Task 3: The 10 Star & Number Patterns (Simple Logic for `n = 4`)
```python
n = 4

# 1. Right triangle (*)              # 2. Inverted triangle (*)
# *                                  # ****
# **                                 # ***
# ***                                # **
# ****                               # *
for i in range(1, n + 1): print("*" * i)
for i in range(n, 0, -1): print("*" * i)

# 3. Floyd's Triangle (1 / 2 3 / 4 5 6 / 7 8 9 10)
num = 1
for row in range(1, n + 1):
    print(" ".join(str(num + c) for c in range(row)))
    num += row

# 4. Row numbers (1 / 1 2 / 1 2 3 / 1 2 3 4)
for row in range(1, n + 1):
    print(" ".join(str(c) for c in range(1, row + 1)))

# 5. Reverse Floyd's Triangle (10 9 8 7 / 6 5 4 / 3 2 / 1)
num = n * (n + 1) // 2
for row in range(n, 0, -1):
    print(" ".join(str(num - c) for c in range(row)))
    num -= row

# 6. Inverted Countdown (5 4 3 2 1 / 4 3 2 1 / ... / 1)
for row in range(5, 0, -1):
    print(" ".join(str(c) for c in range(row, 0, -1)))

# 7, 8, 9. Butterfly / Hollow Diamond Frame (top, bottom, combined)
def butterfly_row(i, n):
    if i == n:
        return "*" * (2 * n - 1)
    spaces = 2 * (n - i) - 1
    return "*" * i + " " * spaces + "*" * i

# Pattern 7 (bottom-up):    for i in range(1, n + 1): print(butterfly_row(i, n))
# Pattern 8 (top-down):     for i in range(n, 0, -1): print(butterfly_row(i, n))
# Pattern 9 (hourglass):    for i in list(range(n, 0, -1)) + list(range(2, n + 1)): print(butterfly_row(i, n))

# 10. Zig-Zag Wave Pattern (rows = 5, 2 waves)
rows, cols = 5, 19
for r in range(rows):
    line = ""
    for c in range(cols):
        cycle_pos = c % (2 * (rows - 1))
        line += "*" if (cycle_pos == r or cycle_pos == 2 * (rows - 1) - r) else " "
    print(line.rstrip())
```

### Task 4: Implementing Stack, Queue, and Deque (OOP Classes)
```python
from collections import deque

class Stack:                      # LIFO (Last In, First Out) — O(1) push/pop
    def __init__(self): self._items = []
    def push(self, x): self._items.append(x)
    def pop(self): return self._items.pop()
    def peek(self): return self._items[-1]
    def is_empty(self): return not self._items

class Queue:                      # FIFO (First In, First Out) — O(1) using deque!
    def __init__(self): self._items = deque()
    def enqueue(self, x): self._items.append(x)
    def dequeue(self): return self._items.popleft()
    def is_empty(self): return not self._items

class MyDeque:                    # Double-ended queue — O(1) both ends
    def __init__(self): self._items = deque()
    def add_front(self, x): self._items.appendleft(x)
    def add_rear(self, x): self._items.append(x)
    def remove_front(self): return self._items.popleft()
    def remove_rear(self): return self._items.pop()
```

### Task 5 & 6: Sorting & Searching Algorithms Summary + Clean Python Implementations
| Algorithm | Simple Idea | Best | Average | Worst | Space | Stable? |
|---|---|---|---|---|---|---|
| **Selection Sort** | Repeatedly find the minimum from unsorted part & swap to front | `O(n^2)` | `O(n^2)` | `O(n^2)` | `O(1)` | No |
| **Bubble Sort** | Repeatedly swap adjacent out-of-order pairs so max "bubbles" right | `O(n)`* | `O(n^2)` | `O(n^2)` | `O(1)` | Yes |
| **Insertion Sort** | Pick next card & insert it into its sorted spot on the left | `O(n)` | `O(n^2)` | `O(n^2)` | `O(1)` | Yes |
| **Merge Sort** | Divide list in half, recursively sort both halves, merge sorted halves | `O(n log n)` | `O(n log n)` | `O(n log n)` | `O(n)` | Yes |
| **Quick Sort** | Pick pivot, partition into `< pivot` and `> pivot`, recurse | `O(n log n)` | `O(n log n)` | `O(n^2)` | `O(log n)` | No |
| **Linear Search** | Check every element from left to right (works on unsorted lists) | `O(1)` | `O(n)` | `O(n)` | `O(1)` | — |
| **Binary Search** | Repeatedly halve a **sorted** list comparing with the middle element | `O(1)` | `O(log n)` | `O(log n)` | `O(1)` | — |

*\*Bubble Sort reaches `O(n)` best case only with an early-exit `swapped` flag.*

```python
# Merge Sort (O(n log n) guaranteed)
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left, right = merge_sort(arr[:mid]), merge_sort(arr[mid:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    return merged + left[i:] + right[j:]

# Quick Sort (average O(n log n))
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    mid  = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + mid + quick_sort(right)

# Binary Search (requires SORTED list — O(log n))
def binary_search(sorted_arr, target):
    lo, hi = 0, len(sorted_arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_arr[mid] == target:
            return mid
        elif sorted_arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```

### Task 7: Removing Duplicates From a List
```python
items = [3, 1, 2, 3, 2, 4, 1]

# Fast, ignores order:
unique_unordered = list(set(items))

# Pythonic & PRESERVES original order (Python 3.7+ dict preserves insertion order!):
unique_ordered = list(dict.fromkeys(items))
print(unique_ordered)   # [3, 1, 2, 4]
```

### Task 8: Complete Banking System Capstone Architecture
The task sheet asks to design a banking system evolving across 3 storage layers:
1. **In-Memory (Dict/OOP):**
   - `Bank` class maintains `accounts: dict[acc_no, Account]`, `total_bank_balance`, `logged_in_user`, and `transactions: list[dict]`.
   - `Account` class stores `acc_no`, hashed password, `balance`, `loans`, and `history`.
   - **Core Operations:** `open_account`, `login`, `logout`, `deposit`, `withdraw` (validate sufficient balance + update `total_bank_balance`), `transfer` (atomic debit + credit), `close_account`, `take_loan(principal, months, annual_rate=0.07)` using the EMI formula:
     $$\text{EMI} = \frac{P \cdot r \cdot (1 + r)^n}{(1 + r)^n - 1}, \quad \text{where } r = \frac{0.07}{12}$$
   - `pay_emi()` deducts from account balance, reduces remaining loan balance, and logs a transaction record.
2. **JSON File Persistence:** Add `StorageBackend` abstraction (`save(state)` / `load()` using `json.dump` / `json.load`) so data survives restarts.
3. **PostgreSQL Persistence:** Swap `JSONStorage` for `PostgresStorage` using parameterized queries (`psycopg2` / SQLAlchemy) with `accounts`, `transactions`, and `loans` tables and `BEGIN / COMMIT / ROLLBACK` transactions for ACID safety during transfers!

---

# Part IV: Technical Interview Questions

> Tailored for technical screening rounds, online assessments, whiteboard coding, and Python backend/data engineering interviews. Every question maps directly to the concepts taught across Notebooks 01–22.

---

## Section A: Core Conceptual & Internals Questions (25 High-Frequency Q&As)

### Q1. How does Python parse indentation without curly braces `{}`? *(Notebook 01)*
**Answer:** Python's lexer maintains an **indentation stack** initialized with `[0]`. For every logical line:
- Same indent as top of stack -> stays in the same block.
- Greater indent -> pushes the new indent count onto the stack and emits an `INDENT` token.
- Smaller indent -> pops larger numbers off the stack, emitting one `DEDENT` token per pop. If the smaller indent doesn't match any level on the stack, Python raises `IndentationError`.

### Q2. Why is `bool` considered a numeric type in Python, and what unexpected bug can that cause? *(Notebook 02)*
**Answer:** `bool` is a direct **subclass of `int`** (`issubclass(bool, int) == True`), where `True == 1` and `False == 0`.
- **Trap:** `[1, True, 0, False].count(True)` returns `2` (not `1`), and `{1: 'a', True: 'b'}` collapses into `{1: 'b'}` because `1 == True` and `hash(1) == hash(True)`!

### Q3. What makes an object hashable in Python, and why can't a `list` or `set` be a dictionary key? *(Notebook 02)*
**Answer:** An object is **hashable** if it has a constant `__hash__()` value throughout its lifetime and supports `__eq__()`, with the invariant `a == b => hash(a) == hash(b)`. Because a `list` or `set` is mutable, mutating it after inserting it as a key would change its hash and make it unreachable in the hash table. Use a **`tuple`** (of hashable items) or **`frozenset`** instead.

### Q4. Explain the difference between `==` and `is`, and why `a = 256; b = 256; a is b` differs from `257`. *(Notebooks 03, 05, 12)*
**Answer:** `==` checks **value equality** (`__eq__`), while `is` checks **object identity** (`id(a) == id(b)` — same object in memory). CPython pre-caches small integers **`-5` to `256`** for performance, so `256` reuses the exact same cached object, whereas `257` allocated in separate statements creates distinct objects. Always use `==` for value comparisons and `is` for singletons (`None`, `True`, `False`).

### Q5. What is operator associativity? Give an example where Python evaluates right-to-left instead of left-to-right. *(Notebook 03)*
**Answer:** Associativity decides evaluation order when operators share the **same precedence**. Most binary operators (`/`, `*`, `+`, `-`) are **left-to-right** (`12 / 3 / 4 == (12 / 3) / 4 == 1.0`), whereas exponentiation **`**`** is **right-to-left** (`2 ** 3 ** 2 == 2 ** (3 ** 2) == 512`, NOT `64`).

### Q6. When should you use `string.Template` instead of f-strings or `str.format()`? *(Notebook 04)*
**Answer:** Whenever the format string comes from **untrusted user input**. Both `str.format()` (which allows attribute traversal like `{user.__class__.__init__.__globals__}`) and dynamic f-strings can leak secrets or execute code. `string.Template` only performs simple `$key` substitution and is safe against format-string injection.

### Q7. How does the `else` clause work on a `for` or `while` loop? *(Notebook 06)*
**Answer:** The loop `else` block executes **only when the loop terminates naturally** (the `for` iterable is exhausted or the `while` condition turns `False`) and **was NOT exited via `break`**. It eliminates boilerplate `found = False` flag variables in search/prime-check loops.

### Q8. What are the cleanest ways to break out of deeply nested loops in Python? *(Notebook 06)*
**Answer:** Because `break` only exits the innermost loop:
1. **Best/Cleanest:** Wrap the nested loops in a helper function and use **`return`**.
2. Use a boolean flag checked after inner loops.
3. Raise & catch a dedicated custom exception.
4. Use the `for...else: continue` / `break` idiom (harder to read for teams).
5. Flatten iteration with a generator (`yield`) or `itertools.product()`.

### Q9. What is the difference between `[x for x in nums if x > 0]` and `[x if x > 0 else 0 for x in nums]`? *(Notebook 07)*
**Answer:**
- `if` at the **end** **filters** elements (output list may be shorter than input).
- `if ... else` at the **front** is a ternary expression that **transforms** elements (output list has the exact same length as input).

### Q10. When should you avoid using list comprehensions? *(Notebook 07)*
**Answer:**
1. On **huge datasets** (builds the entire list in RAM at once — use a generator expression or `itertools`).
2. When you only want **side effects** like printing or logging (wastes memory storing `None`s).
3. When multiple nested loops/conditions make the one-liner unreadable.

### Q11. What is the exact difference between an Iterable and an Iterator? *(Notebook 09)*
**Answer:**
- An **Iterable** implements `__iter__()` and returns a fresh Iterator (e.g., `list`, `dict`, `str`). You cannot call `next()` on it directly.
- An **Iterator** implements **both** `__next__()` (yields one item lazily or raises `StopIteration`) **and** `__iter__()` (returns `self`). It has no `len()`, is single-pass, and remains permanently empty once exhausted.
- **Every Iterator is an Iterable, but not every Iterable is an Iterator.**

### Q12. Why does `itertools.groupby()` often give surprising results if you forget one precondition? *(Notebook 10)*
**Answer:** `groupby()` only groups **consecutive** elements with the same key (like Unix `uniq`), NOT all matching elements across the entire list (unlike SQL `GROUP BY`). If the input isn't **sorted by the grouping key first**, items with the same key split into multiple separate groups!

### Q13. Explain the difference between `dropwhile()`, `takewhile()`, and `filter()`. *(Notebook 10)*
**Answer:** On `[-1, 0, 1, 2, -2]` with `x < 1`:
- `dropwhile` skips leading items while `x < 1` is `True`, then yields **everything remaining** -> `[1, 2, -2]`.
- `takewhile` yields leading items while `x < 1` is `True`, then **stops permanently** -> `[-1, 0]`.
- `filter` tests **every single item** in the iterable -> `[-1, 0, -2]`.

### Q14. How does the `iters = [iter(inputs)] * n; zip(*iters)` chunking idiom work? *(Notebook 11)*
**Answer:** `[iter(inputs)] * n` creates a list holding `n` **references to the exact same single iterator object** in memory. Each time `zip(*iters)` pulls one tuple, it calls `next()` on that shared iterator `n` times sequentially, producing non-overlapping chunks of size `n` in `O(1)` extra memory. Use `zip_longest(*iters)` if the length isn't divisible by `n` so trailing items aren't dropped.

### Q15. Explain Python's variable assignment model. Does `b = a` copy data? *(Notebook 12)*
**Answer:** **No — assignment in Python NEVER copies data.** Variables are references (labels) to objects in memory. `b = a` makes `b` point to the exact same object as `a` (`a is b == True`). Reassigning an immutable object (`a = 20`) binds `a` to a new object leaving `b` untouched, whereas mutating a mutable object (`a.append(4)`) alters the shared memory block seen by both `a` and `b`.

### Q16. What are the parameter ordering rules in Python function definitions and calls? *(Notebook 13)*
**Answer:**
- **Definition order:** `def f(required_pos, default_pos=1, *args, kw_only, kw_default=2, **kwargs):` — non-default positional parameters must precede default parameters.
- **Call order:** All **positional arguments must come before keyword arguments**, otherwise Python raises `SyntaxError: positional argument follows keyword argument`.
- `*args` arrives as a **`tuple`**; `**kwargs` arrives as a **`dict`**.

### Q17. What happens during a circular import, and how do you resolve it properly? *(Notebook 14)*
**Answer:** When module `A` imports `B` at top level and `B` imports `A` at top level, `A` pauses half-initialized while executing `B`. If `B` immediately accesses a function/class defined below `import B` in `A`, Python raises `AttributeError` or `ImportError`.
- **Best Fix:** Extract shared dependencies into a **third module** so dependencies form a clean DAG (no cycle).
- **Quick Fix:** Move one import **inside a function** (deferred import) and guard script execution with `if __name__ == "__main__":`.

### Q18. What is the role of `__init__.py` and `__all__` in a Python package? *(Notebook 15)*
**Answer:**
- `__init__.py` marks a directory as a regular Python package and runs initialization code when the package is first imported.
- `__all__` is a list of public module/symbol names exported when someone runs `from package import *`. Without `__all__`, `from package import *` will NOT auto-discover submodules in the folder — it only exposes already-imported submodules and names defined directly in `__init__.py`.

### Q19. What happens if both `try` and `finally` contain a `return` statement? *(Notebook 16)*
**Answer:** The `finally` block **always executes** right before the function exits, so a `return` inside `finally` **silently overrides** the `return` value (and even suppresses any unhandled exception!) from the `try` block. Avoid putting `return` inside `finally` in production code.

### Q20. When would you choose `collections.deque` over a Python `list`? *(Notebook 17)*
**Answer:** Choose **`deque`** whenever you need fast **`O(1)` appends or pops from the left (front)** — such as BFS queues, sliding windows (`maxlen`), or thread-safe producer-consumer buffers (`list.pop(0)` is `O(n)` because every remaining element shifts!). Choose **`list`** when you need fast **`O(1)` random access by middle index** (`deque[i]` in the middle is `O(n)`).

### Q21. Since Python 3.7+ `dict` already preserves insertion order, why does `OrderedDict` still exist? *(Notebook 17)*
**Answer:** Four distinct capabilities:
1. **`move_to_end(key, last=True/False)`** in `O(1)` — ideal for building an **LRU Cache**.
2. **`popitem(last=False)`** for FIFO popping (`dict.popitem()` is LIFO-only).
3. **Order-sensitive equality (`==`)**: `OrderedDict` treats identical key-values in different orders as **not equal** (`False`); regular `dict` treats them as equal (`True`).
4. Explicitly communicates intent to readers that ordering semantics matter.

### Q22. Explain the difference between Instance Method, `@classmethod`, and `@staticmethod`. *(Notebook 18)*
**Answer:**
- **Instance method:** Automatically receives `self` (the object instance). Reads/modifies instance and class state.
- **`@classmethod`:** Automatically receives `cls` (the class). Used for modifying class-level state or writing **alternative constructors** (like `Employee.from_string(...)`) that work cleanly with subclasses too!
- **`@staticmethod`:** Receives neither `self` nor `cls`. Just a plain utility function logically namespaced inside the class (like `Employee.is_weekend(date)`).

### Q23. Does Python have true private variables? Explain `_var` vs `__var` (Name Mangling). *(Notebook 18)*
**Answer:** No, Python has no compiler-enforced `private` access modifier.
- **`_var`** (single underscore) is a naming convention signaling "internal use / non-public API."
- **`__var`** (double leading underscore, at most 1 trailing underscore) triggers **Name Mangling**: Python rewrites `__var` inside `class Foo` to `_Foo__var`. Its purpose is preventing **accidental attribute/method collisions in subclasses**, not security.

### Q24. What does `@functools.wraps(func)` do inside a decorator, and why is it critical? *(Notebook 20)*
**Answer:** Because a decorator replaces the original function with an inner `wrapper` function, attributes like `__name__`, `__doc__`, `__annotations__`, and `__wrapped__` get overwritten by `wrapper`'s metadata. `@functools.wraps(func)` copies the original function's metadata onto `wrapper`, keeping stack traces, `help()`, logging, and frameworks (Flask/FastAPI/pytest) working properly.

### Q25. Explain the LEGB rule and the difference between `global` and `nonlocal`. *(Notebook 21)*
**Answer:** Python resolves names in **L**ocal -> **E**nclosing -> **G**lobal -> **B**uilt-in order.
- **`global x`** binds `x` inside a function to the **module-level global namespace** (skipping enclosing functions).
- **`nonlocal x`** binds `x` inside a nested function to the **nearest enclosing function's namespace** (and raises `SyntaxError` if `x` only exists globally).

---

## Section B: "Predict the Output & Why?" Tricky Code Round (15 Classic Traps)

Try answering each snippet before checking the explanation!

### Trap 1: Mutating vs. Rebinding a Class Variable *(Notebook 18)*
```python
class Hero:
    skills = ["jump"]
    power = 100

h1, h2 = Hero(), Hero()
h1.skills.append("fly")
h1.power = 500
print(h2.skills, h2.power)
```
**Output:** `['jump', 'fly'] 100`
**Why:** `h1.skills.append("fly")` **mutates** the shared class list `Hero.skills` in-place (affecting `h2`!). `h1.power = 500` **assigns** a brand-new instance attribute in `h1.__dict__`, leaving `Hero.power` (and `h2.power`) at `100`.

---

### Trap 2: `return` Inside `finally` *(Notebook 16)*
```python
def check():
    try:
        return "from try"
    finally:
        return "from finally"

print(check())
```
**Output:** `from finally`
**Why:** `finally` always runs before function exit, and its `return` overrides any pending `return` from `try`.

---

### Trap 3: `bool` Is a Subclass of `int` *(Notebook 02)*
```python
data = [1, 0, True, False, 2]
print(data.count(True), data.count(False))
print({1: "one", True: "true", 1.0: "float"})
```
**Output:**
```text
2 2
{1: 'float'}
```
**Why:** `1 == True == 1.0` and all three share the exact same hash (`hash(1) == hash(True) == hash(1.0)`). In a dict, the first key (`1`) is kept and its value gets overwritten twice!

---

### Trap 4: Decorator Stacking Order *(Notebook 20)*
```python
def add_a(fn):
    return lambda: "A(" + fn() + ")"

def add_b(fn):
    return lambda: "B(" + fn() + ")"

@add_a
@add_b
def hello():
    return "hi"

print(hello())
```
**Output:** `A(B(hi))`
**Why:** Stacked decorators apply **bottom-to-top**: `hello = add_a(add_b(hello))`.

---

### Trap 5: `defaultdict` — `d[key]` vs `d.get(key)` *(Notebook 17)*
```python
from collections import defaultdict
d = defaultdict(list)
print(d.get("missing"))
print(len(d))
print(d["missing"])
print(len(d))
```
**Output:**
```text
None
0
[]
1
```
**Why:** `default_factory` is called by `__missing__`, which is triggered **only by `d[key]` (`__getitem__`)**, NEVER by `.get()`.

---

### Trap 6: `UnboundLocalError` vs LEGB *(Notebook 21)*
```python
x = 10
def test():
    print(x)
    x = 20

test()
```
**Output:** `UnboundLocalError: local variable 'x' referenced before assignment`
**Why:** Because `x = 20` appears inside `test()`, Python compiles `x` as a **local variable** for the entire function body — so `print(x)` tries to read the uninitialized local `x` instead of global `10`!

---

### Trap 7: `ChainMap` Write Behavior *(Notebook 17)*
```python
from collections import ChainMap
a = {"x": 1}
b = {"x": 2, "y": 3}
cm = ChainMap(a, b)
cm["y"] = 99
print(a, b)
```
**Output:** `{'x': 1, 'y': 99} {'x': 2, 'y': 3}`
**Why:** `ChainMap` reads across all dicts, but writes/updates/deletions **only target the first mapping (`a`)**, leaving `b` unchanged!

---

### Trap 8: Exhausting an Iterator Twice *(Notebook 09)*
```python
nums = iter([10, 20, 30])
print(list(nums))
print(list(nums))
```
**Output:**
```text
[10, 20, 30]
[]
```
**Why:** The first `list(nums)` exhausts the iterator. Once exhausted, calling `next()` keeps raising `StopIteration`, so the second pass produces `[]`.

---

### Trap 9: `itertools.groupby()` on Unsorted Input *(Notebook 10)*
```python
from itertools import groupby
items = ["a", "a", "b", "a"]
print([(k, list(g)) for k, g in groupby(items)])
```
**Output:** `[('a', ['a', 'a']), ('b', ['b']), ('a', ['a'])]`
**Why:** `groupby()` only merges **consecutive** identical keys! You must sort `items` first if you want all `'a'`s together.

---

### Trap 10: `for ... else` With and Without `break` *(Notebook 06)*
```python
for i in range(3):
    if i == 5:
        break
else:
    print("A")

for i in range(3):
    if i == 1:
        break
else:
    print("B")
```
**Output:** `A`
**Why:** First loop never hit `break` -> `else` runs (`"A"`). Second loop hit `break` at `i == 1` -> `else` is skipped!

---

### Trap 11: Shared References in `[iter(x)] * 2` vs `[[]] * 2` *(Notebooks 11, 12)*
```python
matrix = [[0] * 2] * 2
matrix[0][0] = 9
print(matrix)
```
**Output:** `[[9, 0], [9, 0]]`
**Why:** Multiplying a list of mutable lists repeats **references to the same inner list** (exact same mechanism behind `[iter(nums)] * n`!). Always create 2D lists with `[[0] * 2 for _ in range(2)]`.

---

### Trap 12: `deque.extendleft()` Reversal *(Notebook 17)*
```python
from collections import deque
d = deque([3, 4])
d.extendleft([1, 2])
print(list(d))
```
**Output:** `[2, 1, 3, 4]`
**Why:** `extendleft` calls `appendleft` for `1` (`[1, 3, 4]`), then `appendleft` for `2` (`[2, 1, 3, 4]`), reversing the added sequence!

---

### Trap 13: Right-to-Left Exponentiation & Negative Slicing *(Notebooks 03, 08)*
```python
print(2 ** 3 ** 2)
s = "abcdef"
print(s[4:1:-1])
print(s[1:4:-1])
```
**Output:**
```text
512
edc
''
```
**Why:** `2 ** (3 ** 2) = 512`. With negative step `-1`, slicing walks backward so `START` must be greater than `END` (`4 > 1` gives `'edc'`; `1 < 4` yields empty string `''`).

---

### Trap 14: `Counter` Subtraction vs `c.subtract()` *(Notebook 17)*
```python
from collections import Counter
c = Counter(a=2, b=1)
d = Counter(a=1, b=3)
print(c - d)
c.subtract(d)
print(c)
```
**Output:**
```text
Counter({'a': 1})
Counter({'a': 1, 'b': -2})
```
**Why:** The binary `-` operator drops zero and negative counts, whereas `.subtract()` mutates in-place and preserves zero/negative counts.

---

### Trap 15: `nonlocal` vs `global` Inside Nested Functions *(Notebook 21)*
```python
x = "G"
def outer():
    x = "E"
    def inner():
        global x
        x = "M"
    inner()
    return x

print(outer(), x)
```
**Output:** `E M`
**Why:** `global x` inside `inner()` modifies the **module global `x`** to `"M"`, leaving `outer()`'s enclosing `x` completely untouched as `"E"`.

---

## Section C: Hands-On Coding & Debugging Interview Challenges (10 Practical Problems)

### Challenge 1: Custom Reusable Range-Like Iterable *(Notebook 09)*
**Prompt:** Implement a custom `Countdown` class that can be iterated over **multiple times** from `n` down to `1` without storing a list in memory.
```python
class Countdown:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        return CountdownIterator(self.start)  # Fresh iterator per loop!

class CountdownIterator:
    def __init__(self, current):
        self.current = current

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        val = self.current
        self.current -= 1
        return val

cd = Countdown(3)
print(list(cd), list(cd))  # [3, 2, 1] [3, 2, 1] — Time: O(n), Space: O(1)
```

---

### Challenge 2: Chunk an Arbitrary Stream Into Batches of Size `n` *(Notebook 11)*
**Prompt:** Write a memory-efficient function `chunked(iterable, n, fillvalue=None)` that works on lists AND generators without dropping leftovers.
```python
from itertools import zip_longest

def chunked(iterable, n, fillvalue=None):
    iters = [iter(iterable)] * n
    return zip_longest(*iters, fillvalue=fillvalue)

print(list(chunked(range(1, 8), 3, fillvalue=0)))
# [(1, 2, 3), (4, 5, 6), (7, 0, 0)] — O(1) memory!
```

---

### Challenge 3: Build an `O(1)` LRU Cache Using `OrderedDict` *(Notebook 17)*
**Prompt:** Implement `LRUCache(capacity)` supporting `get(key)` and `put(key, value)` in `O(1)` time.
```python
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)          # Mark as most recently used
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)   # Evict least recently used (FIFO)!
```

---

### Challenge 4: Write a Timing + Retry Decorator Preserving Metadata *(Notebooks 16, 20)*
**Prompt:** Write a decorator `@retry(times=3)` that retries a failing function up to `times` attempts while preserving `__name__` and `__doc__`.
```python
import functools

def retry(times=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_err = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as err:
                    last_err = err
                    print(f"Attempt {attempt} failed: {err}")
            raise last_err
        return wrapper
    return decorator
```

---

### Challenge 5: Group Words by Anagram Using `defaultdict` *(Notebook 17)*
**Prompt:** Given `["eat", "tea", "tan", "ate", "nat", "bat"]`, group anagrams together in `O(n * k log k)` time.
```python
from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        key = "".join(sorted(w))     # Sorted string is hashable!
        groups[key].append(w)
    return list(groups.values())

print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
# [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```

---

### Challenge 6: Find Top-K Most Frequent Words *(Notebook 17)*
**Prompt:** Return the `k` most frequent words in a text (case-insensitive).
```python
from collections import Counter

def top_k_words(text, k):
    counts = Counter(text.lower().split())
    return counts.most_common(k)

print(top_k_words("Python is great and python is fast and python works", 2))
# [('python', 3), ('is', 2)]
```

---

### Challenge 7: Debug the Mutable Class Attribute & Default Argument Bug *(Notebooks 13, 18)*
**Buggy Code Given by Interviewer:**
```python
class Cart:
    items = []
    def add(self, item, tags=[]):
        tags.append("checked")
        self.items.append((item, tags))
```
**Bugs Identified & Fixed:**
1. `items = []` is a **mutable class variable** shared across all `Cart` objects -> move `self.items = []` into `__init__`.
2. `tags=[]` is a **mutable default argument** evaluated only once at function definition -> change to `tags=None` and initialize `tags = [] if tags is None else list(tags)`.
```python
class Cart:
    def __init__(self):
        self.items = []

    def add(self, item, tags=None):
        tags = [] if tags is None else list(tags)
        tags.append("checked")
        self.items.append((item, tags))
```

---

### Challenge 8: Remove Duplicates While Preserving Order *(Notebooks 02, 22)*
**Prompt:** Remove duplicates from `[4, 2, 4, 1, 2, 3]` preserving first-seen order in `O(n)` time.
```python
def dedup_preserve_order(seq):
    seen = set()
    return [x for x in seq if not (x in seen or seen.add(x))]
    # Or in Python 3.7+: return list(dict.fromkeys(seq))

print(dedup_preserve_order([4, 2, 4, 1, 2, 3]))  # [4, 2, 1, 3]
```

---

### Challenge 9: Implement a Thread-Safe Sliding Window Average *(Notebook 17)*
**Prompt:** Track the moving average of the last `k` numbers arriving in a stream using `O(1)` per update.
```python
from collections import deque

class MovingAverage:
    def __init__(self, k):
        self.window = deque(maxlen=k)
        self.total = 0

    def next_val(self, val):
        if len(self.window) == self.window.maxlen:
            self.total -= self.window[0]
        self.window.append(val)
        self.total += val
        return self.total / len(self.window)
```

---

### Challenge 10: Deep-Updating `ChainMap` Subclass *(Notebooks 17, 18)*
**Prompt:** Subclass `collections.ChainMap` so updating an existing key modifies the exact dictionary layer where that key lives (instead of always writing to layer `0`).
```python
from collections import ChainMap

class DeepChainMap(ChainMap):
    def __setitem__(self, key, value):
        for mapping in self.maps:
            if key in mapping:
                mapping[key] = value
                return
        self.maps[0][key] = value

    def __delitem__(self, key):
        for mapping in self.maps:
            if key in mapping:
                del mapping[key]
                return
        raise KeyError(key)
```

---

# Part V: One-to-One (1:1) Conversational Interview Questions

> **How a 1:1 Interview Differs from a Written Technical Test:**
> In a live one-to-one interview, the interviewer evaluates **clarity of thought**, **plain-English communication**, **real-world judgment**, and how well you handle **follow-up probes** when they push deeper on your answer. Below are **16 realistic 1:1 conversations** mapped to all 22 notebooks — complete with how to answer naturally and how to ace the interviewer's follow-up questions.

---

### 1:1 Question 1 — Explaining Python's Memory Model & Mutability to a Junior Developer *(Notebook 12)*
**Interviewer:** *"If a new teammate asks why modifying `list_b` accidentally changed `list_a`, how would you explain Python's memory model in simple words?"*

- **How to Explain in a 1:1:**
  *"I'd tell them to stop imagining variables as boxes that hold copies of values. In Python, variables are sticky notes pointing to objects in memory. When you write `list_b = list_a`, you didn't duplicate the list — you just put a second sticky note on the exact same list. Because lists are mutable, appending to `list_b` edits that one shared object. For immutable types like `int` or `str`, you can't edit the object in place, so reassigning `a = 20` moves `a`'s sticky note to a brand-new object while `b` keeps pointing to `10`."*
- **Follow-Up Probe 1:** *"Okay, what if I do `list_b = list_a[:]` on a list containing nested lists `[[1, 2], [3, 4]]`?"*
  - **Strong Answer:** *"`list_a[:]` creates a **shallow copy** — the outer list is new, so appending to `list_b` won't affect `list_a`. However, the inner nested lists are still shared references! To make nested mutable objects fully independent, we need `copy.deepcopy(list_a)`."*
- **Follow-Up Probe 2:** *"Why did `a = 100; b = 100; a is b` give `True`, while `a = 500; b = 500; a is b` gave `False` in my REPL?"*
  - **Strong Answer:** *"That's CPython's small-integer cache (`-5` to `256`). It's an implementation optimization, never something code should rely on — that's why we always use `==` for values and `is` only for `None` or identity checks."*

---

### 1:1 Question 2 — Choosing the Right Data Structure Under Pressure *(Notebooks 02, 17)*
**Interviewer:** *"Walk me through how you choose between a `list`, `tuple`, `set`, `dict`, and `deque` in a real project."*

- **How to Explain in a 1:1:**
  *"I start from the access pattern and whether the data should change:*
  - *Need ordered data with fast random indexing and modifications? **`list`**.*
  - *Need a fixed, read-only record (or something hashable to use as a dict key)? **`tuple`** (or **`namedtuple`** when field names improve readability).*
  - *Need unique items and fast `O(1)` 'does this exist?' membership checks? **`set`** (or **`frozenset`** if it needs to be hashable).*
  - *Need `O(1)` key-to-value lookup? **`dict`** (`defaultdict` when grouping/counting, `Counter` for tallies, `ChainMap` for layered configs).*
  - *Need a FIFO queue or sliding window with fast `O(1)` adds/pops from the front? **`collections.deque`** — never `list.pop(0)`."*
- **Follow-Up Probe:** *"Why is `list.pop(0)` bad if I have 1 million queued jobs?"*
  - **Strong Answer:** *"Because a Python `list` is backed by a contiguous array of pointers. Popping index `0` shifts all 999,999 remaining elements left — `O(n)` per pop, turning a loop of `n` pops into `O(n^2)`! `deque.popleft()` uses a doubly linked list of blocks, keeping it `O(1)`."*

---

### 1:1 Question 3 — Handling Large Files Without Running Out of RAM *(Notebooks 07, 09, 10, 11)*
**Interviewer:** *"Suppose you need to process a 50 GB log file on an 8 GB RAM machine — filtering lines, grouping batches of 1,000 records, and transforming them. How would you approach this in Python?"*

- **How to Explain in a 1:1:**
  *"I would avoid list comprehensions and `.readlines()` completely because they load the entire dataset into RAM at once. Instead, I'd build a **lazy iterator pipeline**: iterate directly over the file object (which yields one line at a time), filter lazily with a generator expression or `filter`, slice with `itertools.islice` if testing a sample, and batch into groups of 1,000 using the `itertools` grouper pattern (`[iter(stream)] * 1000` with `zip_longest`). That keeps memory usage practically `O(1)`."*
- **Follow-Up Probe 1:** *"What happens if you pass that generator into two downstream functions?"*
  - **Strong Answer:** *"The first function will **exhaust** the iterator, and the second will see an empty stream! To feed two consumers without re-reading the file, I can either wrap the source in a reusable Iterable class (implementing `__iter__`) or split the stream with `itertools.tee()` — keeping in mind that `tee()` buffers items in RAM if one consumer lags far behind the other."*
- **Follow-Up Probe 2:** *"Would you use `itertools.groupby()` to group log lines by `user_id`?"*
  - **Strong Answer:** *"Only if the logs are already sorted by `user_id`! Since `groupby()` only groups consecutive matching keys, on unsorted logs I'd either stream into a `defaultdict` (if distinct keys fit in memory) or sort externally first."*

---

### 1:1 Question 4 — Designing Clean OOP Classes & Avoiding Hidden Bugs *(Notebook 18)*
**Interviewer:** *"Let's talk OOP in Python. Tell me about a subtle bug people hit with class variables, and how you decide between regular methods, `@classmethod`, `@staticmethod`, and `@property`."*

- **How to Explain in a 1:1:**
  *"The classic trap is putting a mutable default like `abilities = []` as a class variable and doing `self.abilities.append(...)`. Because lists mutate in place, every single instance suddenly shares everyone else's items! Mutable per-object state always belongs inside `__init__` on `self`.*
  *For methods: regular methods need `self`; `@classmethod` gets `cls` and shines for **alternative constructors** like `Employee.from_string(...)` (and works properly when inherited by subclasses like `Developer.from_string(...)`!); `@staticmethod` is for pure utility helpers logically tied to the class; and `@property` lets me expose computed values like `emp.email` or add validation on assignment without breaking existing callers who use attribute syntax."*
- **Follow-Up Probe 1:** *"What actually happens behind the scenes when I call `emp.apply_raise()`?"*
  - **Strong Answer:** *"Python looks up `apply_raise` on `Employee`, binds `emp` as the first argument (`self`), and runs `Employee.apply_raise(emp)`."*
- **Follow-Up Probe 2:** *"How does Python handle 'private' attributes in a subclass hierarchy?"*
  - **Strong Answer:** *"By convention `_attr` marks internal APIs. When I specifically need to prevent a subclass from accidentally overriding a base class helper method or internal attribute, I use double leading underscores `__attr`, which triggers **name mangling** (`_BaseClass__attr`)."*

---

### 1:1 Question 5 — Real-World Use of Decorators *(Notebook 20)*
**Interviewer:** *"Have you written custom decorators? Explain how they work without buzzwords, and tell me two mistakes developers commonly make when writing them."*

- **How to Explain in a 1:1:**
  *"Simply put, a decorator is a function that takes another function, wraps it inside an inner function to run extra code before or after, and returns the wrapper. It works because Python functions are objects and inner functions form closures that remember the wrapped function. In real apps, it's awesome for cross-cutting concerns like logging (`@trace`), auth checks, timing, or retries so business functions stay clean.*
  *Two super common mistakes:*
  1. *Forgetting `*args, **kwargs` in the wrapper, which breaks any decorated function that accepts parameters.*
  2. *Forgetting `@functools.wraps(func)`, which wipes out the function's `__name__` and `__doc__` and turns every decorated function into `'wrapper'` during debugging or API routing."*
- **Follow-Up Probe:** *"If I stack `@auth_required` on top of `@log_call`, which wrapper runs first when the user calls the function?"*
  - **Strong Answer:** *"At **definition time**, they wrap bottom-to-top: `auth_required(log_call(view))`. That means at **call time**, the outermost wrapper (`auth_required`) executes **first**, and only if auth passes does it call `log_call`'s wrapper, which then calls `view`! That distinction between wrap order and call order is super important."*

---

### 1:1 Question 6 — Debugging a Production Circular Import *(Notebook 14)*
**Interviewer:** *"You join a growing Python codebase and get `ImportError: cannot import name 'X' from partially initialized module 'A' (most likely due to a circular import)`. Walk me through what happened and how you fix it long-term."*

- **How to Explain in a 1:1:**
  *"When Python imports a module for the first time, it executes top-level code from top to bottom. If `A` imports `B` before defining `X`, and `B` immediately imports `X` from `A`, Python sees `A` is already half-loaded in `sys.modules` — without `X` yet — and crashes.*
  - *Short-term/tactical fix: move one of the imports inside the function where it's actually needed (deferred import) so both modules finish loading top-level definitions first.*
  - *Long-term/architectural fix: circular imports are a code smell showing blurred boundaries. I extract the shared models or helpers into a third neutral module (e.g., `shared.py` or `models.py`) so both `A` and `B` depend downward on `shared.py` with zero cycle."*
- **Follow-Up Probe:** *"Why did someone's test script run code unintentionally every time another module imported it?"*
  - **Strong Answer:** *"They forgot to guard their script entry point with `if __name__ == '__main__':`! Without that guard, top-level execution statements run on the very first `import`."*

---

### 1:1 Question 7 — Exception Handling Best Practices *(Notebook 16)*
**Interviewer:** *"A junior developer wrote `try: ... except: pass` around a database call. What's wrong with that, and how would you refactor it?"*

- **How to Explain in a 1:1:**
  *"Bare `except: pass` is one of the most dangerous patterns in Python: first, bare `except:` catches `BaseException` — including `KeyboardInterrupt` (Ctrl+C) and `SystemExit`! Second, silently swallowing exceptions hides real bugs like typos (`NameError`) or broken data (`TypeError`) so failures surface much later with zero clues.*
  *I would catch only the **specific expected exceptions** (e.g., `except (ValueError, ConnectionError) as err:`), log meaningful context, clean up resources in `finally` (or a `with` context manager), and use a bare **`raise`** if I only want to log before letting the caller handle the error."*
- **Follow-Up Probe:** *"Would you ever put a `return` statement inside a `finally` block?"*
  - **Strong Answer:** *"Never! A `return` in `finally` silently overrides the `return` from `try` and even swallows uncaught exceptions — making bugs virtually invisible."*

---

### 1:1 Question 8 — Scope, Closures & `LEGB` in Action *(Notebook 21)*
**Interviewer:** *"How does Python decide which variable `x` you're referring to when the same name exists in multiple places? And when do you reach for `nonlocal` vs `global`?"*

- **How to Explain in a 1:1:**
  *"Python follows the **LEGB** rule: **L**ocal (current function) -> **E**nclosing (outer nested functions) -> **G**lobal (module level) -> **B**uilt-in (`len`, `print`, etc.). Reading follows LEGB automatically, **but assigning (`x = ...`) always creates a Local variable by default**.*
  - *If a nested closure (like a counter or stateful decorator) needs to update a variable from its enclosing outer function, I use **`nonlocal x`**.*
  - *If a function needs to rebind a module-level variable, **`global x`** does that — though in production code I prefer passing parameters/returning values or encapsulating state in a class rather than mutating globals, because globals make testing and concurrency harder."*
- **Follow-Up Probe:** *"Why does `print(x); x = 5` inside a function raise `UnboundLocalError` even when `x = 1` exists globally?"*
  - **Strong Answer:** *"Scope binding is decided at **compile time**, not line-by-line at runtime. Because `x = 5` appears anywhere in the function, Python marks `x` as local for the entire function — so `print(x)` tries to read a local variable before it has been assigned."*

---

### 1:1 Question 9 — Designing the Banking System From `task_sheet.ipynb` *(Notebooks 14, 15, 16, 18, 22)*
**Interviewer:** *"Suppose we ask you to design the Banking System from your task sheet — starting in-memory, moving to JSON, and later migrating to PostgreSQL. How do you structure the code so switching databases doesn't force a rewrite?"*

- **How to Explain in a 1:1:**
  *"I'd separate **business logic** from **storage** using clean packages and OOP:*
  1. *Domain classes: `Account` (balance, password hash, loans), `Transaction` (`namedtuple` or class with timestamp, type, amount), and `BankService` (handles open/close, login/logout, deposit/withdraw, transfers, 7% EMI loan logic, and maintaining total bank vault balance).*
  2. *A repository/storage interface (`BaseStorage` with `load_account`, `save_account`, `record_txn`) with three swappable implementations: `MemoryStorage` (Python `dict`), `JsonStorage` (`json` file), and `PostgresStorage` (SQL tables with database `BEGIN/COMMIT/ROLLBACK` transactions so money is never lost halfway through a transfer).*
  3. *Custom exceptions like `InsufficientFundsError` and `AuthenticationError` instead of returning magic strings or `-1`."*
- **Follow-Up Probe:** *"What subtle money bug would happen if you stored balances as Python `float`?"*
  - **Strong Answer:** *"Binary floating-point rounding errors (like `0.1 + 0.2 == 0.30000000000000004`)! For financial apps, I'd store amounts as `decimal.Decimal` or integer minor units (paise/cents)."*

---

### 1:1 Question 10 — String Formatting & Security *(Notebook 04)*
**Interviewer:** *"In a web app where customers can customize email subject templates like `'Hello {name}'`, should we evaluate their template with `.format()` or f-strings?"*

- **How to Explain in a 1:1:**
  *"Neither! For our own developer-authored strings on Python 3.6+, **f-strings** are my default because they are fastest and cleanest. But if a **user supplies the format string**, `.format()` is a security vulnerability — an attacker could submit `{user.__init__.__globals__}` to dump environment secrets or API keys! For user-supplied templates, I always use **`string.Template`** (`$name` with `.safe_substitute()`)."*

---

### 1:1 Question 11 — Comprehensions vs. Loops vs. `map`/`filter` *(Notebooks 06, 07, 10)*
**Interviewer:** *"Some developers try to rewrite every loop as a clever one-line comprehension or `map`/`lambda`. What's your philosophy during code reviews?"*

- **How to Explain in a 1:1:**
  *"Readability wins every time. A simple one-level list, set, or dict comprehension is faster and more Pythonic than a `.append()` loop or `map(lambda ...)`. But the moment a comprehension has 2+ nested loops, complex branching, side effects (like `print()`), or operates on huge data that shouldn't sit in memory, I switch to a clear `for` loop or a lazy generator expression. Smart-looking code that takes a teammate 3 minutes to decode is bad code."*

---

### 1:1 Question 12 — `OrderedDict` vs. `dict` & Building an LRU Cache *(Notebook 17)*
**Interviewer:** *"My teammate says `OrderedDict` is completely obsolete since Python 3.7 made `dict` ordered. Do you agree?"*

- **How to Explain in a 1:1:**
  *"For basic insertion order, yes — plain `dict` is smaller and faster and should be the default. However, `OrderedDict` is **not** obsolete! Whenever I need frequent reordering — like implementing an **LRU cache** — `OrderedDict` gives me `O(1)` `move_to_end(key)` and FIFO popping via `popitem(last=False)`. Also, `OrderedDict` checks key order during `==` comparisons, whereas plain `dict` ignores order."*

---

### 1:1 Question 13 — Explaining Bytecode & Why Functions Are Faster Than Global Code *(Notebooks 19, 21)*
**Interviewer:** *"Why do people say running a tight loop inside a function is noticeably faster in Python than running the exact same loop at the module's global level?"*

- **How to Explain in a 1:1:**
  *"If you inspect a function with `dis.dis()`, local variables are accessed with the **`LOAD_FAST`** bytecode instruction, which is a direct index lookup into a fixed C array — extremely fast. At global scope, variables use **`LOAD_GLOBAL`**, which performs a dictionary hash lookup in `globals()` (and potentially `builtins`) on every iteration!"*
- **Follow-Up Probe:** *"Does Python compile to machine code like C?"*
  - **Strong Answer:** *"Standard CPython compiles `.py` source to platform-independent **bytecode** (`.pyc` in `__pycache__`), which is then executed by the stack-based Python Virtual Machine (PVM) — not directly to native CPU machine instructions."*

---

### 1:1 Question 14 — Packages, `__all__`, and Module Search Shadowing *(Notebooks 14, 15)*
**Interviewer:** *"A developer created a helper script named `json.py` in their project folder and suddenly `import json; json.loads(...)` crashed with `AttributeError`. Why did that happen, and how does `sys.path` explain it?"*

- **How to Explain in a 1:1:**
  *"When Python imports a module, it searches built-in modules first, then `sys.path` — and index `0` of `sys.path` is the **script's own directory**, which comes **before** the standard library! So Python imported their local `json.py` instead of the standard library `json` module. The fix is simply never naming local files after standard-library or third-party modules."*
- **Follow-Up Probe:** *"And why do we avoid `from my_package import *` in production packages?"*
  - **Strong Answer:** *"First, without `__all__` defined in `__init__.py`, it doesn't even import submodules reliably. Second, wildcard imports pollute the local namespace, break static linters/IDE go-to-definition, and make it impossible to tell where a function came from."*

---

### 1:1 Question 15 — Sorting, Searching & Algorithm Trade-Offs *(Notebook 22 — `task_sheet.ipynb`)*
**Interviewer:** *"You need to look up a user ID repeatedly in a list of 1 million records. Would you use Linear Search, Binary Search, or something else?"*

- **How to Explain in a 1:1:**
  *"It depends on how often we query and whether the data changes:*
  - *Single one-off lookup on unsorted data -> **Linear Search** `O(n)` (sorting first would cost `O(n log n)`, which is slower for 1 lookup!).*
  - *Read-heavy sorted data or range queries (e.g., 'IDs between 100 and 500') -> **Binary Search** `O(log n)` (~20 comparisons for 1 million items!).*
  - *Frequent exact-match lookups by ID -> index into a Python **`dict` / `set`** once in `O(n)`, giving **`O(1)`** average lookups afterward!"*
- **Follow-Up Probe:** *"Between Merge Sort and Quick Sort, when would you pick Merge Sort?"*
  - **Strong Answer:** *"Merge Sort guarantees `O(n log n)` even in the worst case and is **stable** (preserves relative order of equal keys), whereas basic Quick Sort can degrade to `O(n^2)` on bad pivots (though Quick Sort uses less extra memory in-place). Python's built-in `.sort()` uses **Timsort**, which combines Merge Sort and Insertion Sort for `O(n log n)` worst case and `O(n)` on nearly sorted data."*

---

### 1:1 Question 16 — `for...else` & Nested Loop Exit Design *(Notebook 06)*
**Interviewer:** *"If you see a colleague using `for ... else` or raising a custom exception just to break out of a nested loop, how would you discuss it in a code review?"*

- **How to Explain in a 1:1:**
  *"`for...else` is genuinely idiomatic for simple search or prime-checking loops — once you read `else` as 'if no `break` occurred', it removes messy boolean flags cleanly. However, for breaking out of **nested loops**, raising a custom exception or using the clever `for...else: continue / break` trick hurts readability for most teams. My preferred refactor is almost always extracting the nested loop into a small, well-named helper function and using **`return`** — it's instantly clear, testable, and exits all loop levels cleanly in one statement."*

---

# Part VI: 5-Minute Pre-Interview Cheat Sheet

### 1. Mutability & Hashability Quick Table
| Type | Mutable? | Ordered? | Hashable? | Can Be Dict Key / Set Element? |
|---|---|---|---|---|
| `int`, `float`, `bool`, `complex`, `None` | No | — | Yes | Yes |
| `str`, `bytes` | No | Yes | Yes | Yes |
| `tuple` | No | Yes | Only if all elements are hashable | Yes (if elements hashable) |
| `frozenset` | No | No | Yes | Yes |
| `list`, `bytearray` | **Yes** | Yes | **No** | **No** |
| `set` | **Yes** | No | **No** | **No** |
| `dict` | **Yes** | Insertion order (3.7+) | **No** | **No** |

### 2. High-Yield Rules to Remember Under Pressure
- **Indentation:** Stack starts at `[0]` -> emits `INDENT` / `DEDENT` tokens; never mix tabs and spaces.
- **`bool` & `int`:** `issubclass(bool, int)` is `True`; `True == 1`, `False == 0`.
- **Precedence:** `()` highest -> `**` (right-to-left!) -> unary -> `*, /, //, %` -> `+, -` -> shifts -> `& ^ |` -> comparisons (`==, is, in`) -> `not` -> `and` -> `or` lowest.
- **Formatting:** User-supplied -> `Template`; else Python 3.6+ -> f-strings; else `.format()`.
- **Slicing:** `[START:END:STEP]` -> `START` inclusive, `END` exclusive; `[::-1]` reverses; `a[:]` shallow-copies.
- **Iterables vs Iterators:** Iterable has `__iter__()`; Iterator has `__iter__()` (returns `self`) + `__next__()` (raises `StopIteration`). Single-pass exhaustion!
- **`itertools` Gotchas:** `groupby()` requires **sorted input**; `zip()` truncates to shortest (`zip_longest()` pads); `[iter(x)] * n` repeats the **same iterator reference**.
- **Memory Model:** Assignment **never copies**; CPython caches ints `-5..256`; never use `is` for numeric/string equality.
- **Imports:** `sys.path` checks built-ins -> script dir -> `PYTHONPATH` -> stdlib. Fix circular imports by extracting a 3rd module or deferring import inside a function. `__all__` controls `from pkg import *`.
- **Exceptions:** Catch specific exceptions before `Exception`; never put `return` in `finally` (it overrides `try`'s `return`!).
- **`collections`:** `ChainMap` (writes top layer only), `Counter` (missing key = `0`; `-` keeps positives only), `deque` (`O(1)` ends, `maxlen`), `defaultdict` (`__missing__` on `d[k]`, NOT `.get()`), `namedtuple` (`_make`, `_asdict`, `_replace`), `OrderedDict` (`move_to_end`, `popitem(last=False)`, order-sensitive `==`).
- **OOP:** Lookup = `instance.__dict__` -> `Class.__dict__` -> Bases (MRO). Mutating class variable affects ALL instances; assigning `self.x = ...` shadows for that instance only. `__x` triggers name mangling `_Class__x`.
- **Decorators:** Apply bottom-to-top; always use `*args, **kwargs` and `@functools.wraps(func)`.
- **Scope:** **L**ocal -> **E**nclosing -> **G**lobal -> **B**uilt-in. `nonlocal` rebinds Enclosing; `global` rebinds Global.
- **Bytecode (`dis.dis`):** `LOAD_FAST` (local array) beats `LOAD_GLOBAL` (dict lookup).
