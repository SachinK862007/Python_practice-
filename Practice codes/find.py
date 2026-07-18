fn = input("Enter the file name: ")
file = open(fn, 'r')
text = file.read()  # Read the content of the file
file.close()

text = text.lower()

words = text.split()

freq = {}
for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)

print("Top 10 most frequent words:")

for word, count in sorted_words[:10]:
    print(word, ":", count)


# to see the output give the file name as "test.txt"  durining the output 