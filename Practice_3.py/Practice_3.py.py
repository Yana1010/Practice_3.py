# ------------------------------------------------------------------------------
# Task 1. Assigning a Function to a Variable
# ------------------------------------------------------------------------------
print("--- Task 1. Assigning a Function to a Variable ---")
def square(x):
    return x * x

f = square
result_1 = f(5)
print(f"Результат f(5): {result_1}")
print("Пояснення:")
print("- Чому це працює: В Python функції є об'єктами першого класу. Ім'я функції є посиланням на об'єкт.")
print("- Що зберігає f: Змінна 'f' копіює це посилання і стає альтернативним ім'ям (аліасом) для 'square'.\n")


# ------------------------------------------------------------------------------
# Task 2. List of Functions
# ------------------------------------------------------------------------------
print("--- Task 2. List of Functions ---")
def add_one(x): return x + 1
def double(x): return x * 2

operations = [add_one, double, square]
number = 10

# Послідовне застосування функцій ланцюжком (pipeline) до початкового числа
current_value = number
for func in operations:
    current_value = func(current_value)
print(f"Результат для числа 10 після всіх функцій: {current_value}\n")


# ------------------------------------------------------------------------------
# Task 3. Universal Function
# ------------------------------------------------------------------------------
print("--- Task 3. Universal Function ---")
def apply(func, x):
    return func(x)

print(f"apply(square, 5) -> {apply(square, 5)}")
print(f"apply(double, 5) -> {apply(double, 5)}\n")


# ------------------------------------------------------------------------------
# Task 4. Calculator via Functions
# ------------------------------------------------------------------------------
print("--- Task 4. Calculator via Functions ---")
def calculate(operation, a, b):
    return operation(a, b)

add = lambda x, y: x + y
mul = lambda x, y: x * y
sub = lambda x, y: x - y

print(f"Додавання (5 + 3): {calculate(add, 5, 3)}")
print(f"Множення (5 * 3): {calculate(mul, 5, 3)}")
print(f"Віднімання (5 - 3): {calculate(sub, 5, 3)}\n")


# ------------------------------------------------------------------------------
# Task 5. Custom Map-like Function
# ------------------------------------------------------------------------------
print("--- Task 5. Custom Map-like Function ---")
def map_custom(func, data):
    return [func(item) for item in data]

result_5 = map_custom(lambda x: x * x, [1, 2, 3])
print(f"Результат map_custom: {result_5}\n")


# ------------------------------------------------------------------------------
# Task 6. Function Generator
# ------------------------------------------------------------------------------
print("--- Task 6. Function Generator ---")
def multiplier(n):
    def inner(x):
        return x * n
    return inner

times3 = multiplier(3)
print(f"times3(5) -> {times3(5)}\n")


# ------------------------------------------------------------------------------
# Task 7. Closure
# ------------------------------------------------------------------------------
print("--- Task 7. Closure ---")
def make_adder(n):
    def adder(x):
        return x + n
    return adder

add10 = make_adder(10)
print(f"add10(5) -> {add10(5)}")
print("Пояснення:")
print("- Closure (замикання) — це внутрішня функція, яка зберігає доступ до змінних")
print("  з області видимості батьківської функції, навіть після того, як та завершила роботу.\n")


# ------------------------------------------------------------------------------
# Task 8. Operations Table
# ------------------------------------------------------------------------------
print("--- Task 8. Operations Table ---")
operations_dict = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b if b != 0 else "Error"
}

result_8 = operations_dict["+"](2, 3)
print(f"operations['+'](2, 3) -> {result_8}\n")


# ------------------------------------------------------------------------------
# Task 9. Dynamic Strategy Selection
# ------------------------------------------------------------------------------
print("--- Task 9. Dynamic Strategy Selection ---")
def sort_asc(data): return sorted(data)
def sort_desc(data): return sorted(data, reverse=True)

strategies = {
    "asc": sort_asc,
    "desc": sort_desc
}

test_data = [5, 1, 4, 2]
chosen_strategy = "desc"
result_9 = strategies[chosen_strategy](test_data)
print(f"Сортування '{chosen_strategy}' для {test_data}: {result_9}\n")


# ------------------------------------------------------------------------------
# Task 10. Building a Pipeline
# ------------------------------------------------------------------------------
print("--- Task 10. Building a Pipeline ---")
def pipeline(data, steps):
    current_data = data
    for step in steps:
        current_data = step(current_data)
    return current_data

result_10 = pipeline(
    [1, 2, 3, 4],
    [
        lambda x: [i for i in x if i % 2 == 0],
        lambda x: [i * i for i in x]
    ]
)
print(f"Результат pipeline: {result_10}\n")


# ------------------------------------------------------------------------------
# Task 11. Data Processing
# ------------------------------------------------------------------------------
print("--- Task 11. Data Processing ---")
numbers = [1, 2, 3, 4, 5]

def process(data, func):
    return [func(x) for x in data]

result_11 = process(numbers, lambda x: x * 10)
print(f"Початкові: {numbers} -> Оброблена (x * 10): {result_11}\n")


# ------------------------------------------------------------------------------
# Task 12. Transaction Processing
# ------------------------------------------------------------------------------
print("--- Task 12. Transaction Processing ---")
transactions = [100, 200, 300]

def apply_tax(amount): return amount * 1.20
def apply_discount(amount): return amount * 0.90

def process_transactions(data, financial_rule):
    return [financial_rule(amount) for amount in data]

print(f"Транзакції: {transactions}")
print(f"З податком:  {process_transactions(transactions, apply_tax)}")
print(f"Зі знижкою:  {process_transactions(transactions, apply_discount)}\n")


# ------------------------------------------------------------------------------
# Task 13. Rule Engine
# ------------------------------------------------------------------------------
print("--- Task 13. Rule Engine ---")
rules = [
    lambda x: x + 10,
    lambda x: x * 2,
    lambda x: x - 5
]

def apply_rules(value, rules):
    current_value = value
    for rule in rules:
        current_value = rule(current_value)
    return current_value

result_13 = apply_rules(5, rules)
print(f"Результат обробки правила для 5: {result_13}\n")


# ------------------------------------------------------------------------------
# Task 14. Functional Calculator Engine
# ------------------------------------------------------------------------------
print("--- Task 14. Functional Calculator Engine ---")
engine = {
    "add": lambda a, b: a + b,
    "mul": lambda a, b: a * b,
    "square": lambda a: a * a
}

# Виклики функцій через структуру двигуна (engine)
print(f"Engine 'add'(10, 5) -> {engine['add'](10, 5)}")
print(f"Engine 'mul'(4, 5)   -> {engine['mul'](4, 5)}")
print(f"Engine 'square'(6)   -> {engine['square'](6)}")
