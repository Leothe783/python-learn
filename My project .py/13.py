import random 
secret = random.randint(1, 20)
guess = 0

print("I am thinking of a number between 1 and 20.")

while guess != secret:
  guess = int(input("Take a guess: "))

  if guess < secret:
    print("Too low!")
  elif guess > secret:
    print("Too high!")

print("You got it! The number was", secret)