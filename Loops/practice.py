while 'k':
    sentence=input("Enter a Sentence:")
    if len(sentence)==0:
        print("{} is an Invalid Sentence".format(sentence))
    else:
        res = "valid"
        for word in sentence:

            if word==' ':
                continue
            elif not word.isalpha():
                res="Invalid"
                break
        if res=="Invalid":
            print("{} is Invalid".format(sentence))
        elif res=="valid":
            print("{} is Valid".format(sentence))
            break
