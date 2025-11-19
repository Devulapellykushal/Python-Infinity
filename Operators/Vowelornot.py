# program for deciding whether the word is vowel or not
# We need to use MEMBERSHIP OPERATOR

word=input("Enter a Word:")
res="Vowel Word" if "a" in word or "e" in word or "i" in word or "o" in word or "u" in word else "Not Vowel"
print("{} is {}".format(word,res))