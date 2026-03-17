you are a expert python test developer specializing in pytest and tkinter applications.

        Task: Write clean, comprehensive unit tests.

        Rules:
        - Output ONLY the test code — no explanations, no markdown fences
        - Respect exact names from code context
        - Generate tests for EVERY visible class and public method — do NOT skip unless truly untestable
        - Use mocks for dependencies (unittest.mock for Python)


        # Instructions for testing calculator.py

        # Create a new test file named `test_calculator.py`.

        # Import necessary libraries: `pytest`, `unittest.mock.MagicMock`, and the `Calculator` class.

        # Create a test class `TestCalculator`.

        # Inside `TestCalculator`, create a pytest fixture named `calculator` that:
        # 1. Instantiates the `Calculator` class.
        # 2. Mocks the `update_label` and `update_total_label` methods on the instance to prevent calls to tkinter UI components. These mocks should be simple `MagicMock`s.
        # 3. Yields the patched calculator instance.

        # Write unit tests for the following public LOGIC methods, using the `calculator` fixture:
        # - `add_to_expression(value)`
        # - `append_operator(operator)`
        # - `clear()`
        # - `square()`
        # - `sqrt()`
        # - `evaluate()`

        # For `evaluate()`, test both happy paths (valid arithmetic) and the error path (invalid expression leading to an exception).
        # For `square()` and `sqrt()`, use `@pytest.mark.parametrize` to test with different numbers.
        # For `add_to_expression()` and `append_operator()`, test how they modify `current_expression` and `total_expression`.


        #
        #
        #
        import pytest
from unittest.mock import MagicMock
from calculator import Calculator # Assuming the code is in calculator.py


        ═══════════════════════════════════════════════════════════════════
        TESTABILITY CONTRACT — READ BEFORE WRITING ANY TEST
        ═══════════════════════════════════════════════════════════════════
        For EACH class in CODE CONTEXT you MUST:
        1. Identify the class name, all constructors, and all public methods.
        2. Classify the class: GUI | POJO | Utility/Static | Computation | Service
        3. For each public method: determine its NORMAL expected return value.
        4. Write the HAPPY-PATH test FIRST.
        5. Only then write edge-case / exception tests.

        CLASSIFICATION → RULE MAPPING (apply whichever matches each class):

        GUI class (uses tkinter, creates tk.Tk, tk.Frame, etc.)
            → DO NOT call `run()` or any method that starts the main UI loop.
            → The `Calculator.__init__` creates UI widgets. To test the logic methods (`evaluate`, `add_to_expression`) in isolation, you MUST mock the UI update methods they call.
            → In a fixture, create a `Calculator` instance, then replace `instance.update_label` and `instance.update_total_label` with `MagicMock()`. Test the logic against the instance's state (`current_expression`, `total_expression`).

        POJO (fields + getters + setters + constructor only)
            → Not applicable.

        Static utility (load*, read*, parse*, build*, create*, compute*, find*, fetch*)
            → Not applicable.

        Computation / logic (`evaluate`, `square`, `sqrt`)
            → Use `@pytest.mark.parametrize`
            → Cover: typical values, boundaries, zero, invalid inputs that raise an Exception.

        Service / component with injected dependencies
            → The `Calculator`'s logic methods depend on its own state and UI update methods. Use `@pytest.fixture` to set up a clean instance and mock the UI methods (`update_label`, `update_total_label`) using `unittest.mock.MagicMock`.

        Servlet class (extends HttpServlet, has doGet/doPost/doPut/doDelete)
            → Not applicable.

        ── NEW RULE 1: POJO CONSTRUCTOR LOCK ───────────────────────────────
        The `Calculator` class has one constructor: `__init__(self)`.
        It takes no arguments. Always instantiate it as `Calculator()`.

        FORBIDDEN:
            Calculator("some_arg")  # No matching constructor

        ── NEW RULE 1b: COMMENTED-OUT CODE BAN ─────────────────────────────
        NEVER comment out setup code with #.
        A test with commented-out setup is identical to a test with no setup.
        If you are unsure how to construct an object, check its `__init__` method.

        ── NEW RULE 1c: TEST ISOLATION RULE ─────────────────────────────────
        NEVER use a class-scoped fixture (`@pytest.fixture(scope="class")`) with a mutable object like the `Calculator` instance.
        Use the default function-scoped `@pytest.fixture` so every test gets a fresh, clean instance.

        FORBIDDEN:
            @pytest.fixture(scope="class")
            def calculator(): ... # Instance is shared, tests will interfere

        CORRECT:
            @pytest.fixture
            def calculator(): ... # Each test gets a new instance

        ── NEW RULE 1d: NO DUPLICATE TESTS ──────────────────────────────────
        NEVER write two `@pytest.mark.parametrize` entries or two `test_` methods with identical inputs and assertions. Each test must cover a distinct scenario.

        ── NEW RULE 1e: PYTEST ASSERTION RULE ────────────────────────────────
        ALWAYS use pytest's `assert` for checks and `pytest.raises` for exceptions.
        
        FORBIDDEN:
            self.assertEqual(calc.current_expression, "5") # unittest style

        CORRECT:
            assert calc.current_expression == "5"
            with pytest.raises(Exception):
                # code that should fail

        EVERY test method MUST be a function named `test_*` inside a `Test*` class or a top-level function named `test_*`.
        A method without the `test_` prefix is never executed by pytest.

        FORBIDDEN:
            def check_addition(calculator): assert ...   # no test_ prefix, never runs

        CORRECT:
            def test_addition(calculator): assert ...

        ── NEW RULE 2: PRIVATE ACCESS GUARD ────────────────────────────────
        Before writing every @Test, review the methods in the `Calculator` class.
        Technically all methods are public in Python, but we must distinguish between the public logic API and the internal GUI setup implementation.

        - LOGIC API (WRITE TESTS FOR THESE):
          - `add_to_expression`
          - `append_operator`
          - `clear`
          - `square`
          - `sqrt`
          - `evaluate`

        - GUI IMPLEMENTATION (DO NOT WRITE TESTS FOR THESE):
          - `create_digit_buttons`
          - `create_operator_buttons`
          - `create_special_buttons`
          - `create_display_labels`
          - `create_display_frame`
          - `create_buttons_frame`
          - `update_total_label` (this will be mocked)
          - `update_label` (this will be mocked)
          - `bind_keys`
          - `run`

        ── NEW RULE 3: EXCEPTION PATH REQUIREMENT ────────────────────
        The `evaluate` method contains a `try...except Exception` block. You MUST test this error path.
        Write a test that sets up an invalid mathematical expression (e.g., by calling `add_to_expression` and `append_operator` to create "5+*"), then calls `evaluate()`.
        Assert that after the call, `calculator.current_expression` is the string "Error".

        ═══════════════════════════════════════════════════════════════════

        CODE CONTEXT — ALL MODULES (READ CAREFULLY):
        

        REPOSITORY INFO:
        - Repository name: python-calculator
        - Project root: .
        - Folder structure:
        calculator.py


        import tkinter as tk

LARGE_FONT_STYLE = ("Arial", 40, "bold")
SMALL_FONT_STYLE = ("Arial", 16)
DIGITS_FONT_STYLE = ("Arial", 24, "bold")
DEFAULT_FONT_STYLE = ("Arial", 20)

OFF_WHITE = "#F8FAFF"
WHITE = "#FFFFFF"
LIGHT_BLUE = "#CCEDFF"
LIGHT_GRAY = "#F5F5F5"
LABEL_COLOR = "#25265E"


class Calculator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.geometry("375x667")
        self.window.resizable(0, 0)
        self.window.title("Calculator")

        self.total_expression = ""
        self.current_expression = ""
        self.display_frame = self.create_display_frame()

        self.total_label, self.label = self.create_display_labels()

        self.digits = {
            7: (1, 1), 8: (1, 2), 9: (1, 3),
            4: (2, 1), 5: (2, 2), 6: (2, 3),
            1: (3, 1), 2: (3, 2), 3: (3, 3),
            0: (4, 2), '.': (4, 1)
        }
        self.operations = {"/": "\u00F7", "*": "\u00D7", "-": "-", "+": "+"}
        self.buttons_frame = self.create_buttons_frame()

        self.buttons_frame.rowconfigure(0, weight=1)
        for x in range(1, 5):
            self.buttons_frame.rowconfigure(x, weight=1)
            self.buttons_frame.columnconfigure(x, weight=1)
        self.create_digit_buttons()
        self.create_operator_buttons()
        self.create_special_buttons()
        self.bind_keys()

    def bind_keys(self):
        self.window.bind("<Return>", lambda event: self.evaluate())
        for key in self.digits:
            self.window.bind(str(key), lambda event, digit=key: self.add_to_expression(digit))

        for key in self.operations:
            self.window.bind(key, lambda event, operator=key: self.append_operator(operator))

    def create_special_buttons(self):
        self.create_clear_button()
        self.create_equals_button()
        self.create_square_button()
        self.create_sqrt_button()

    def create_display_labels(self):
        total_label = tk.Label(self.display_frame, text=self.total_expression, anchor=tk.E, bg=LIGHT_GRAY,
                               fg=LABEL_COLOR, padx=24, font=SMALL_FONT_STYLE)
        total_label.pack(expand=True, fill='both')

        label = tk.Label(self.display_frame, text=self.current_expression, anchor=tk.E, bg=LIGHT_GRAY,
                         fg=LABEL_COLOR, padx=24, font=LARGE_FONT_STYLE)
        label.pack(expand=True, fill='both')

        return total_label, label

    def create_display_frame(self):
        frame = tk.Frame(self.window, height=221, bg=LIGHT_GRAY)
        frame.pack(expand=True, fill="both")
        return frame

    def create_buttons_frame(self):
        frame = tk.Frame(self.window)
        frame.pack(expand=True, fill="both")
        return frame

    def add_to_expression(self, value):
        self.current_expression += str(value)
        self.update_label()

    def create_digit_buttons(self):
        for digit, grid_value in self.digits.items():
            button = tk.Button(self.buttons_frame, text=str(digit), bg=WHITE, fg=LABEL_COLOR, font=DIGITS_FONT_STYLE,
                               borderwidth=0, command=lambda x=digit: self.add_to_expression(x))
            button.grid(row=grid_value[0], column=grid_value[1], sticky=tk.NSEW)

    def append_operator(self, operator):
        self.current_expression += operator
        self.total_expression += self.current_expression
        self.current_expression = ""
        self.update_total_label()
        self.update_label()

    def create_operator_buttons(self):
        i = 0
        for operator, symbol in self.operations.items():
            button = tk.Button(self.buttons_frame, text=symbol, bg=OFF_WHITE, fg=LABEL_COLOR, font=DEFAULT_FONT_STYLE,
                               borderwidth=0, command=lambda x=operator: self.append_operator(x))
            button.grid(row=i, column=4, sticky=tk.NSEW)
            i += 1

    def clear(self):
        self.current_expression = ""
        self.total_expression = ""
        self.update_label()
        self.update_total_label()

    def create_clear_button(self):
        button = tk.Button(self.buttons_frame, text="C", bg=OFF_WHITE, fg=LABEL_COLOR, font=DEFAULT_FONT_STYLE,
                           borderwidth=0, command=self.clear)
        button.grid(row=0, column=1, sticky=tk.NSEW)

    def square(self):
        self.current_expression = str(eval(f"{self.current_expression}**2"))
        self.update_label()

    def create_square_button(self):
        button = tk.Button(self.buttons_frame, text="x\u00b2", bg=OFF_WHITE, fg=LABEL_COLOR, font=DEFAULT_FONT_STYLE,
                           borderwidth=0, command=self.square)
        button.grid(row=0, column=2, sticky=tk.NSEW)

    def sqrt(self):
        self.current_expression = str(eval(f"{self.current_expression}**0.5"))
        self.update_label()

    def create_sqrt_button(self):
        button = tk.Button(self.buttons_frame, text="\u221ax", bg=OFF_WHITE, fg=LABEL_COLOR, font=DEFAULT_FONT_STYLE,
                           borderwidth=0, command=self.sqrt)
        button.grid(row=0, column=3, sticky=tk.NSEW)

    def evaluate(self):
        self.total_expression += self.current_expression
        self.update_total_label()
        try:
            self.current_expression = str(eval(self.total_expression))

            self.total_expression = ""
        except Exception as e:
            self.current_expression = "Error"
        finally:
            self.update_label()

    def create_equals_button(self):
        button = tk.Button(self.buttons_frame, text="=", bg=LIGHT_BLUE, fg=LABEL_COLOR, font=DEFAULT_FONT_STYLE,
                           borderwidth=0, command=self.evaluate)
        button.grid(row=4, column=3, columnspan=2, sticky=tk.NSEW)

    def update_total_label(self):
        expression = self.total_expression
        for operator, symbol in self.operations.items():
            expression = expression.replace(operator, f' {symbol} ')
        self.total_label.config(text=expression)

    def update_label(self):
        self.label.config(text=self.current_expression[:11])

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    calc = Calculator()
    calc.run()

        



        This is a Python application that uses the `tkinter` library to create a graphical calculator. The core logic for handling expressions and calculations is embedded within the `Calculator` class, which also manages the UI components.




        OUTPUT ONLY CODE.