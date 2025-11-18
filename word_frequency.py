def word_frequency(sentence):
    words = sentence.lower().split()
    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1
    
    return freq

sentence = "the cat and the hat"
result = word_frequency(sentence)
print(result)  
