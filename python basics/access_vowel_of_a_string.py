sentence="the quick brown fox jumps over a lazy dog."
vowel=0
for letters in sentence:
    if letters == "a" or letters == "e" or letters == "i" or letters == "o" or letters == "u":
        vowel+=1
print("vowel count:",vowel)