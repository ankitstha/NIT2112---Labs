try:
    a = 0
    b = 50 / a
    print("Hello, World!")
except ZeroDivisionError as zero_error:
    print(zero_error)

print("This will still be printed, even if an exception occurs.")