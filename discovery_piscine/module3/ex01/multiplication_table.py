#!/usr/bin/env python3
number = int(input("Enter a number: "))
counter = 0
while counter < 10:
    result = number * counter
    print(number, "x", counter, "=", result)
    counter += 1