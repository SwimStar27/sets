# Guess the Secret Set Game

secret_set = {3, 7, 12, 18, 25}
correct_guesses = 0

num_guesses = int(input("How many guesses would you like to make? "))

for i in range(num_guesses):
    guess = int(input("Enter a number: "))

    if guess in secret_set:
        print("Correct Guess!")
        correct_guesses += 1
    else:
        print("Not in the Secret Set!")

print("Game Over!")
print("Total Correct Guesses:", correct_guesses)