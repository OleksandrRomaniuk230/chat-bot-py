name: str = input("Enter your name: ").strip()

while True:
    try:
        age: int = int(input("Enter your age: ").strip())
        break
    except ValueError:
        print("Age must be an integer.")

stack: str = input("Enter your technology stack: ").strip()

print("\nUser questionnaire:")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Stack: {stack}")