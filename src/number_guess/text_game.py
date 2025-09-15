import random


def run():
	# The beginning
	print(
		"Welcome to the guessing game. \n"
		"You have 5 chances to guess the randomly selected number. "
		"You choose the range of the numbers. \nHave fun!"
	)

	# Choosing the range
	lowest = int(input("\nChoose the lowest number: "))
	highest = int(input("Choose the highest number: "))

	# Clarifying the rules
	print(f"\nYou have 5 chances to guess the number between {lowest} and {highest}. Good luck.")

	# Random selector and starting values
	number = random.randint(lowest, highest)
	chances = 5
	counter = 0

	# Let the games begin. In a loop. And adjusting the values based on how many guesses you have already had so I cna fuck with them.
	while chances != 0:
		chances -= 1
		counter += 1
		guess = int(input("\nWhat's your guess? "))

		if guess == number:
			print(f"Wow! Congratulations, you have beaten the game in {counter} guesses.")
			break

		elif chances == 0 and guess != number:
			print(f"The number was {number}. Better luck next time!")

		elif guess > number:
			print(f"Nope, sorry. You have {chances} chances left. \nHint: Try a lower number.")

		elif guess < number:
			print(f"Nope, sorry. You have {chances} chances left. \nHint: Try a higher number.")

