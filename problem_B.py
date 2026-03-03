words = ["apple","banana","apple","orange","banana","apple"]

def count_words(word_list):
    frequency = {}

    for word in word_list:
        if word in frequency:
            frequency[word] +=1
        else:
            frequency[word] =1
    return frequency

def find_most_frequent(freq_dict):
    most_common = max(freq_dict,key=freq_dict.get)
    return most_common

frequency_dict = count_words(words)
find_most_frequent_word = find_most_frequent(frequency_dict)

print("Word Frequency: ",frequency_dict)
print("Most Frequency Word: ",find_most_frequent(frequency_dict))