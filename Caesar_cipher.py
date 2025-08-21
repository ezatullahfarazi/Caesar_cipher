text = input("Dear user, please enter your text: ")
result = ""
for letter in text:
    if not letter.isalpha():
          continue
    elif letter.upper() == "Z":
         result += "A"
    else:
        letter = letter.upper()
        encoded_text = ord(letter) + 1 #attempting to change letter to the next letter.
        letter = chr(encoded_text)
        result += letter
print(result)
