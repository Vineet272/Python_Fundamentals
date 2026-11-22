#1st: check if file contains contaisn the word or not
# word= "twinkle"
# f = open(r"D:\Projects\Python Foundation\Chapter9_Files\poem.txt", "r+")
# data = f.read()

# if("twinkle" in data):
#     print("Present")
# else: print("not present")
# f.close()


#2nd: Highscore read and update from the file
# import random
# def snakeGame(rounds):
#     win_against = {"s": "w", "w": "g", "g": "s"}  #simple stronger ones are keys and which they can defeat is their values like snake > water
#     characters = ["s","w","g"]
#     h_score = 0
#     c_score = 0
#     for i  in range(rounds):
#         choice = input("Enter your choice: ").lower()
#         if(choice not in characters):
#             print("Invalid Input, Please only between 's','w' or 'g' only.") #if any user entered something else apart "s,"wand "g", we should capture it
#             choice = input("Enter your choice again: ")

#         computer = random.choice(characters) #randomly choosing from character list

#         if(choice == computer):
#             print(f"{choice} vs {computer}")
#             print("It's a draw")
#         # elif((choice == "s" and computer == "w") or (choice == "g" and computer == "s") or (choice == "w" and computer == "g") ):
#         elif(win_against[choice] == computer):   #to reduce these checks we use our dictionary, choice is "s" then value is "w" and if computer also "w" than defeated 
#             h_score+=1
#             print(f"{choice} vs {computer}")
#             print("You score 1 point")
#         else:
#             c_score+=1
#             print(f"{choice} vs {computer}")
#             print("Computer score 1 point")
#     return h_score
# with open(r"D:\Projects\Python Foundation\Chapter9_Files\highscore.txt", "r") as file:
#     fscore = file.read()  
#     high_score = int(fscore)
# print("Let's play Snake Water Gun ")
# print("Sanke: s, Water: w, Gun: g")
# print("Current High Score: ",high_score)
# rounds = int(input("Enter the number of rounds: "))
# current_score = snakeGame(rounds)
# if(current_score > high_score):
#     wscore = str(current_score)
#     print("Congrats you have created a new High Score", current_score)
#     with open(r"D:\Projects\Python Foundation\Chapter9_Files\highscore.txt", "w+") as file:
#         file.write(wscore)
# else: print("Your failed to defeat the Highscore")


#3RD program to generate multiplication table in different different files
# def gentable(n):
#     table = ""
#     for i in range(2,n+1):
#         path = r"D:\Projects\Python Foundation\Chapter9_Files\tables"+f"\{i}_tables.txt"
#         for j in range(1,11):
#             table = f"{i} X {j} = {i*j}\n"
#             with open(path,"a") as file:
#                 file.write(table)

# n = int(input("Enter the max number to print table of: "))
# gentable(n)

#4th to replace the word and update it back in the file
# word = "hero"
# with open(r"D:\Projects\Python Foundation\Chapter9_Files\4th.txt", "r") as f:
#     content = f.read()

# updated = content.replace("hero","villian")

# with open(r"D:\Projects\Python Foundation\Chapter9_Files\4th.txt","w") as fi:
#     fi.write(updated)

#5th same 4th one but a list of words not a single word
# words = ["hero","nayak","good"]
# with open(r"D:\Projects\Python Foundation\Chapter9_Files\4th.txt", "r") as f:
#     content = f.read()

# for word in words:
#     content = content.replace(word,"*" *len(word))

# with open(r"D:\Projects\Python Foundation\Chapter9_Files\4th.txt","w") as fi:
#     fi.write(content)


#6th scan a log file weatrher it contains that word or not
# with open(r"D:\Projects\Python Foundation\Chapter9_Files\log.txt", "r") as f:
#     content = f.read()

# if("python" in content):
#     print("Python keyword found in logs")
# else: print("Python keyword not found in logs")


#7th remove the content of the file 
# with open(r"D:\Projects\Python Foundation\Chapter9_Files\log.txt", "w") as f:
#     f.write("")