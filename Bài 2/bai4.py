text =  input("Nhập một chuỗi: ")
n=int (input("Nhập n: "))

text=text.lower()

clean_text=""
for i in text:
    if i.isalnum() or i.isspace():
        clean_text+=i
words=clean_text.split()

for word in words:
    if word in word_count:
        word_count[word]+=1
    else:
        word_count[word]=1
sorted_words=sorted(word_count.items(), key=lambda x: x[1], reverse=True)
print(f"Top {n} từ xuất hiện nhiều nhất:")
for i in range(min(n, len(sorted_words))):
    word, count = sorted_words[i]
    print(f"{word}: {count} lần")