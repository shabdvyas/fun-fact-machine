#!/usr/bin/env python3
"""Fun Fact Machine - surprising facts about animals, space, food and more.

Run:  python3 fun_fact_machine.py [--category CATEGORY] [--count N] [--demo]
"""
import argparse
import random

FACTS = {
    "animals": [
        "Octopuses have three hearts.",
        "A group of flamingos is called a flamboyance.",
        "Honeybees can recognise human faces.",
        "Sea otters hold hands while they sleep so they don't drift apart.",
        "A snail can sleep for up to three years.",
        "Wombat poop is cube-shaped.",
    ],
    "space": [
        "One day on Venus is longer than one year on Venus.",
        "Neutron stars are so dense that a teaspoon of one would weigh about a billion tonnes.",
        "There are more stars in the universe than grains of sand on all of Earth's beaches.",
        "The footprints left by Apollo astronauts on the Moon will last about 100 million years.",
        "Saturn would float in water because it is less dense than water.",
    ],
    "food": [
        "Honey never spoils — archaeologists have tasted 3,000-year-old honey and found it edible.",
        "Bananas are berries, but strawberries are not.",
        "Carrots were originally purple.",
        "Peanuts are one of the ingredients in dynamite.",
        "Apples float because they are 25% air.",
    ],
    "science": [
        "Your body produces about 25 million new cells every second.",
        "Hot water can freeze faster than cold water — the Mpemba effect.",
        "Sound travels about 4.3 times faster in water than in air.",
        "The human nose can detect about one trillion different smells.",
        "Glass is neither a liquid nor a solid — it is an amorphous solid.",
    ],
    "history": [
        "The Great Wall of China is held together in places by sticky rice mortar.",
        "The first oranges weren't orange — they were green in Southeast Asia.",
        "Albert Einstein was offered the presidency of Israel in 1952.",
        "The Eiffel Tower grows about 15 cm taller in summer as the iron expands.",
    ],
}


def get_fact(category=None):
    """Return (category, fact)."""
    cat = category if category in FACTS else random.choice(list(FACTS))
    return cat, random.choice(FACTS[cat])


def main():
    parser = argparse.ArgumentParser(description="Get a surprising fun fact.")
    parser.add_argument("--category", choices=list(FACTS), help="Fact category")
    parser.add_argument("--count", type=int, default=1, help="How many facts")
    parser.add_argument("--demo", action="store_true", help="Non-interactive demo (3 facts)")
    args = parser.parse_args()

    count = 3 if args.demo else max(1, args.count)
    for _ in range(count):
        cat, fact = get_fact(args.category)
        print(f"🤯 [{cat}] {fact}")


if __name__ == "__main__":
    main()
