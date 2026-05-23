import re
import string
from collections import defaultdict, Counter

# Load the file 
with open("dummy.txt", "r") as f:
    raw_text = f.read()

# Helper: extract clean words (letters only, lowercased) 
def get_words(text):
    """Return all word tokens (stripped of punctuation) from the text."""
    return re.findall(r"[a-zA-Z']+", text)

words_raw  = get_words(raw_text)                     
words_clean = [re.sub(r"[^a-zA-Z]", "", w).lower()  
               for w in words_raw]
words_clean = [w for w in words_clean if w]          


print("=" * 60)
print("1. WORD LENGTH DISTRIBUTION")
print("=" * 60)

length_groups = {"less than 5": [], "5 letters": [], "6 letters": [],
                 "7 letters": [], "more than 7": []}

for word in words_clean:
    n = len(word)
    if   n < 5: length_groups["less than 5"].append(word)
    elif n == 5: length_groups["5 letters"].append(word)
    elif n == 6: length_groups["6 letters"].append(word)
    elif n == 7: length_groups["7 letters"].append(word)
    else:        length_groups["more than 7"].append(word)

for label, bucket in length_groups.items():
    print(f"  {label:>12}: {len(bucket):>4}  |  e.g. {bucket[:5]}")

# 2. Words that appear more than once

print("\n" + "=" * 60)
print("2. WORDS APPEARING MORE THAN ONCE")
print("=" * 60)

freq = Counter(words_clean)
repeated = {word: count for word, count in freq.items() if count > 1}
repeated_sorted = dict(sorted(repeated.items(), key=lambda x: x[1], reverse=True))

print(f"  Total repeated words (unique): {len(repeated_sorted)}\n")
print(f"  {'Word':<20} {'Count':>5}")
print(f"  {'-'*20} {'-'*5}")
for word, count in repeated_sorted.items():
    print(f"  {word:<20} {count:>5}")

# 3. Words starting with a vowel

print("\n" + "=" * 60)
print("3. WORDS STARTING WITH A VOWEL")
print("=" * 60)

vowels = set("aeiou")
vowel_words = [w for w in words_clean if w and w[0] in vowels]
vowel_freq  = Counter(vowel_words)

print(f"  Total occurrences  : {len(vowel_words)}")
print(f"  Unique vowel-words : {len(vowel_freq)}\n")
print(f"  {'Word':<20} {'Count':>5}")
print(f"  {'-'*20} {'-'*5}")
for word, count in sorted(vowel_freq.items()):
    print(f"  {word:<20} {count:>5}")

# 4. Total number of words

print("\n" + "=" * 60)
print("4. TOTAL NUMBER OF WORDS")
print("=" * 60)
print(f"  Total words in file: {len(words_clean)}")

# 5. Total number of sentences

print("\n" + "=" * 60)
print("5. TOTAL NUMBER OF SENTENCES")
print("=" * 60)

sentences = re.split(r'(?<=[.!?])\s+', raw_text.strip())
sentences  = [s for s in sentences if s.strip()]
print(f"  Total sentences: {len(sentences)}")
for i, s in enumerate(sentences, 1):
    preview = s[:70].replace("\n", " ")
    print(f"    [{i}] {preview}{'...' if len(s) > 70 else ''}")

# 6. Total number of punctuation marks

print("\n" + "=" * 60)
print("6. TOTAL PUNCTUATION MARKS")
print("=" * 60)

punct_counts = Counter(ch for ch in raw_text if ch in string.punctuation)
total_punct  = sum(punct_counts.values())

print(f"  Total punctuation marks: {total_punct}\n")
print(f"  {'Mark':<10} {'Name':<20} {'Count':>5}")
print(f"  {'-'*10} {'-'*20} {'-'*5}")
punct_names = {
    '.': 'Period', ',': 'Comma', ';': 'Semicolon', ':': 'Colon',
    '!': 'Exclamation', '?': 'Question mark', '-': 'Hyphen',
    "'": 'Apostrophe', '"': 'Double quote', '(': 'Open paren',
    ')': 'Close paren', '/': 'Slash', '\u2019': 'Right apostrophe',
}
for mark, count in sorted(punct_counts.items(), key=lambda x: x[1], reverse=True):
    name = punct_names.get(mark, "Other")
    print(f"  {repr(mark):<10} {name:<20} {count:>5}")

# 7. Words grouped by starting letter

print("\n" + "=" * 60)
print("7. WORDS GROUPED BY STARTING LETTER")
print("=" * 60)

alpha_groups = defaultdict(set)
for word in words_clean:
    if word:
        alpha_groups[word[0]].add(word)

for letter in sorted(alpha_groups.keys()):
    group = sorted(alpha_groups[letter])
    print(f"\n  [{letter.upper()}]  ({len(group)} unique word(s))")
    # wrap list at ~70 chars per line
    line, line_len = "    ", 4
    for w in group:
        if line_len + len(w) + 2 > 70:
            print(line)
            line, line_len = "    " + w + ", ", 4 + len(w) + 2
        else:
            line    += w + ", "
            line_len += len(w) + 2
    if line.strip():
        print(line.rstrip(", "))

print("\n" + "=" * 60)
print("ANALYSIS COMPLETE")
print("=" * 60)
