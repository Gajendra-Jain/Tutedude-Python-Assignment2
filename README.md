# Python Programs Documentation

## Program 1: Odd or Even Checker

### Description
This program checks whether a given number is odd or even.

### Functionality
- **Input**: Accepts an integer from the user
- **Logic**: Uses the modulo operator (`%`) to determine if the number is divisible by 2
- **Output**: Displays whether the number is even or odd

### How It Works
```
number % 2 == 0  →  Even number
number % 2 == 1  →  Odd number
```

### Example
```
Input: 7
Output: 7 is odd

Input: 10
Output: 10 is even
```

---

## Program 2: Sum of Numbers 1 to 50

### Description
This program calculates the sum of all numbers from 1 to 50 using a for loop.

### Functionality
- **Input**: No user input required
- **Logic**: Iterates through numbers 1 to 50 and accumulates their sum
- **Output**: Displays the total sum

### How It Works
The program uses a `for` loop with `range(1, 51)` to iterate through each number and adds it to a running total using `+=`.

### Result
```
Sum = 1 + 2 + 3 + ... + 50 = 1275
```

### Time Complexity
- **O(n)** where n = 50 iterations

---

## Summary
Both programs demonstrate fundamental Python concepts: control structures.
