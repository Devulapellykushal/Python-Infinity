# write a py program which will accept a line of text and print only vowels and consonants seperately
# HOMEWORK
s=input("Enter text:").strip()
for ch in s:
    if ch.lower() in ['a','e','i','o','u']:
        print("Vowel------>",ch)
    elif ch.lower() not in ['a','e','i','o','u',' ']:
        print("Consonant-->",ch)



