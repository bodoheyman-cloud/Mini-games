import random
while True:
   print("1)choose rbs game or 2)guessing game?")
   chose = input()
   if chose == "2":
     life = 0
     predict = random.randint(1, 10)
     while life < 3:
      guess = int(input("enter the prediction: "))
      if predict == guess:
          print("correct answer!")
          break
      else:
          print("try again")
          life += 1
     if life == 3:
       print("you're out of chances")
       print("the number was " +str(predict))
   if chose == "1":
      print("rock or paper or scissors? #note type exit to close terminal")
      while True:
       game = ["rock", "paper", "scissors"]
      guessing = random.choice(game)
      player_guess = input("enter the word: ")
      if str(guessing) == str(player_guess):
       print("draw")
       print("com guess was "+str(guessing))
      elif str(guessing) == "rock" and str(player_guess) == "scissors":
       print("com won!")
       print("com guess was "+str(guessing))
      elif guessing == "paper" and str(player_guess) == "rock":
       print("com won!")
       print("com guess was "+str(guessing))
      elif str(guessing) == "scissors" and str(player_guess) == "paper":
       print("com won!")
       print("com guess was "+str(guessing))
      elif str(guessing) == "rock" and str(player_guess) == "paper":
       print("player won!")
       print("com guess was "+str(guessing))
      elif str(guessing) == "paper" and str(player_guess) == "scissors":
       print("player won!")
       print("com guess was "+str(guessing))
      elif str(guessing) == "scissors" and str(player_guess) == "rock":
       print("player won!")
       print("com guess was "+str(guessing))
      elif player_guess == "exit":
           break
      else:
       print("you stupid? enter rock or paper or scissors -_-")