#Project: Mad Libs
name = input("Enter a name: ")
adjective = input("Enter an adjective: ")
animal = input("Enter an animal: ")
verb = input("Enter a verb (past tense): ")
place = input("Enter a place: ")

story = (
    f"One sunny morning, {name} found a very {adjective} {animal} "
    f"sitting in the kitchen. It {verb} all the way to {place} "
    f"before anyone could stop it!"
)

print(story)