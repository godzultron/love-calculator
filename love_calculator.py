# love_calculator.py

import random
import time

def calculate_love(name1: str, name2: str) -> int:
    """
    Calculate a 'love percentage' between two names.
    The logic uses the ASCII sum of characters + random variation.
    """
    # Clean names
    name1 = name1.strip().lower()
    name2 = name2.strip().lower()

    # Basic calculation idea
    combined_value = sum(ord(c) for c in (name1 + name2))
    random_factor = random.randint(1, 50)
    love_score = (combined_value + random_factor) % 101  # keep in range 0-100

    return love_score

def show_loading():
    print("\nCalculating your love percentage", end="")
    for _ in range(3):
        print(".", end="", flush=True)
        time.sleep(0.7)
    print("\n")

def main():
    print("💖 Welcome to the Love Calculator 💖")
    print("------------------------------------")

    # Take user input
    name1 = input("Enter your name: ").strip()
    name2 = input("Enter your partner's name: ").strip()

    if not name1 or not name2:
        print("⚠️ Please enter valid names!")
        return

    # Show fake loading animation
    show_loading()

    # Calculate love
    love_percent = calculate_love(name1, name2)

    # Display results
    print(f"💞 The love percentage between {name1.title()} and {name2.title()} is: {love_percent}% 💞")

    # Fun interpretation
    if love_percent > 90:
        print("💍 Perfect match! You’re made for each other!")
    elif love_percent > 70:
        print("❤️ Great chemistry! Keep the love alive.")
    elif love_percent > 50:
        print("💓 There’s potential — work on understanding each other.")
    elif love_percent > 30:
        print("💘 Not bad, but maybe more friendship than love!")
    else:
        print("💔 Hmm... maybe just friends?")

if __name__ == "__main__":
    main()
