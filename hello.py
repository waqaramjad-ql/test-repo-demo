def greet(name):
      """Return a greeting message."""
      return f"Hello, {name}!"


def add(a, b):
      """Return the sum of two numbers."""
      return a + b


def is_even(n):
      """Return True if n is even, False otherwise."""
      return n % 2 == 0


if __name__ == "__main__":
      print(greet("World"))
      print(add(3, 4))
      print(is_even(6))
  
