def count_words(sentence:str)->int:
    word_count = 0
    inside_word = False

    for ch in sentence:
        if ch!=" " and ch!= '\t' and not inside_word:
            word_count = word_count + 1
            inside_word = True
        elif ch == " " or ch =='\t':
            inside_word = False
    return word_count
sentence = input("enter a senetence:")
result = count_words(sentence)
print("count of word:", result)