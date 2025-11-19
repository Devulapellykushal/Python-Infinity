# write a py program which will accept any word and decide whether it is vowel word or not
word=input("Enter a word:")
found="not vowel word"
for ch in word:
    if ch.lower() in ['a','e','i','o','u']:
        found="Vowel Word"
print("{} is {}".format(word,found))
