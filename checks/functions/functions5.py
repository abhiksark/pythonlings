assert callable(make_greeting), "make_greeting should be a function"
assert make_greeting("Alice") == "Hello, Alice!", "make_greeting('Alice') should return 'Hello, Alice!'"
assert make_greeting("Bob", "Hi") == "Hi, Bob!", "make_greeting('Bob', 'Hi') should return 'Hi, Bob!'"
assert make_greeting("World") == "Hello, World!", "make_greeting('World') should return 'Hello, World!'"
assert make_greeting("Eve", "Hey") == "Hey, Eve!", "make_greeting('Eve', 'Hey') should return 'Hey, Eve!'"
print("functions5 ✓")
