# Do Not modify
def recursive_chatbot(n):
    recursive_chatbot_helper(n, n)


def recursive_chatbot_helper(last_num, depth):
    prefix = "____"
    if depth < 0:
        print("Error!")
        return
    if depth == 0:
        print(f"{prefix * (last_num - depth)}Hi! My name is Chatbot-{last_num}.")
        print(f"{prefix * (last_num - depth)}Oh, I don't have any friends.")
        print(f"{prefix * (last_num - depth)}That's all from me.")
        return


'''O
utput Format:
Indentation: Each level of recursion must be prefixed with
____
(four underscores).
Introduction: Every chatbot must first introduce itself with the line, "Hi! My name is Chatbot-
{chatbot_number}."
Recursive Step (depth > 0): After introducing itself, the chatbot must say, "Let me introduce
my Chatbot friends."
Base Case (depth == 0): The final chatbot must say "Oh, I don't have any friends." instead of
"Let me introduce my Chatbot friends."
Sign-off: Every chatbot must print "That's all from me." as its final words, after its recursive
calls (if any) have f
ully completed.
Input Validation:
If the initial input n is less than 0, the f
unction should print "Error!".'''
