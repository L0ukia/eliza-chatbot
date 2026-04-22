import re
import random

#Δημιουργία προκαθορισμένων πρότυπα απαντήσεων
response = {
    "hello": ["Hello, how can I help you?"], 
    "I feel (.*)": ["Why do you feel {}?"],
    "I am (.*)": ["Why do you say you're {}?", "How long have you been {}?"],
    "I'm (.*)": ["Why are you {}", "How long have you been {}?"],
    "I (.*) you": ["Why do you {} me?", "What makes you think you {} me?"],
    "I (.*) myself": ["Why do you {} yourself?", "What makes you think you {} yourself?"],
    "(.*) sorry (.*)": ["There's no need to apologize.", "What are you apologizing for?"],
    "(.*) friend (.*)": ["Tell me more about your friend.", "How do your friends make you feel?"],
    "yes": ["You seem quite sure.", "Okay, but can you elaborate."],
    "no": ["Why not?", "Okay, but can you elaborate."],
    "(.*)" : ["Please tell me more.", "Let's change focus a bit... tell me about your family.", "Can you elaborate on that?"],
    "": ["Why do you think that?", "Please tell me more.", "Let's change focus a bit... tell me about your family.", "Can you elaborate on that?"],
    

}

#Συνάρτηση που θα ταιριάζει την είσοδο του user με τα προκαθορισμένα πρότυπα προτάσεων
def match_response(input_text):
  for pattern, response_list in response.items():
    matches = re.match(pattern, input_text.lower())
    if matches:
      chosen_response = random.choice(response_list)
      return chosen_response.format(*matches.groups())

  return "I'm sorry I don't understand what you're saying"

#Δημιουργία main για εκκίνηση του chatbot
print("Welcome to the Eliza Phychotherapist Chatbot")
while True:
  user_input = input("You: ")
  if user_input.lower() == "bye":
    print("Eliza: Goodbye.")
    break
  else:
    print("Eliza: " + match_response(user_input))
