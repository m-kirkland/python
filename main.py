import random
import wikipedia

def string_to_list(input_string):
  processed_list = input_string.split()
  return processed_list


def adj_occurrs(word1, word2):
  count = 0
  for i in range(len(dataset) - 1):
    if dataset[i] == word1 and dataset[i + 1] == word2:
      count += 1
  return count


def find_adj(word):
  adjacent_words = []
  for i in range(len(dataset) - 1):
    if dataset[i] == word:
      adjacent_words.append(dataset[i + 1])
  return adjacent_words


def nextword(firstword):
  nextword_possibles = find_adj(firstword)

  word_counts = {}
  for possible_word in nextword_possibles:
    count = adj_occurrs(firstword, possible_word)
    word_counts[possible_word] = count

  top_5 = list(word_counts.keys())
  random.shuffle(top_5)
  top_5 = top_5[:5]
  nextword = random.choice(top_5)

  return nextword


def remove_punctuation(text_list):
  punctuation_chars = '''!()-[];:'"\,<>./?@#$%^&*_~='''
  cleaned_list = []
  for text in text_list:
    cleaned_text = ""
    for char in text:
        if char not in punctuation_chars:
            cleaned_text += char
    cleaned_list.append(cleaned_text)

  return cleaned_list


def lowercase_list(text_list):
  return [text.lower() for text in text_list]


dataset_str = string_to_list(open('traindata.txt', 'r').read())
dataset_lower = lowercase_list(dataset_str)
dataset = remove_punctuation(dataset_lower)

nextword_ask = input('First word: ')
words = [nextword_ask]

for i in range(1, 6):
  words.append(nextword(words[i - 1]))

print(*words)
