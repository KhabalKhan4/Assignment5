# Task 1 “Secret PIN Code”

# correct_pin = "1234"

# attempts = 3

# while attempts > 0:
#     attempts -=1
#     password = input("Enter PIN:")
#     if password == correct_pin:
#         print("Access granted!")
#         break
#     else:
#         print(f"Incorrect PIN. Remaining attempts:{attempts}")
#         if attempts == 0:
#             print("Card Blocked!")


# Task 2 “Sum of Even Numbers”


# total = 0

# n = int(input("Enter positive number:"))

# if n > 0:

#  for i in range(1, n + 1 ):


#     if i % 2 == 0:
#         total += i

#  print(f"“The sum of even numbers from 1 to {n} is: {total}")


# else:
#  print("Invalid number")

# total = 0

# n = int(input("Enter positive number:"))

# for i in range(2 , n + 1 , 2):
#     total += i
# print(f"“The sum of even numbers from 1 to {n} is: {total}")

# Task 3 “Text Filter — Skip Digits”

txt = input("Enter Text: ")

result = " "

for char in txt:
    if char.isdigit():
        continue
    result += char
print(result)
