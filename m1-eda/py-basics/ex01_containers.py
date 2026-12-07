text = "the quick brown fox jumps over the lazy dog the fox"

# 1) list：按顺序列出所有单词（保留重复）
words = text.split()
print("1) 单词列表:", words)


for w in words:
    print(w)

# 2) dict：统计每个词出现几次

counts = {}
for w in words:
    if w in counts:
        counts[w] +=1
    else:
        counts[w]=1
print(len(set(words)))

# 提示：遍历 words，对每个 word 做 counts[word] += 1
#      但第一次遇到的词，counts[word] 还不存在 —— 想想怎么处理
print("词频:", counts)

# 3) set：有多少个不同的词
# 提示：把 words 变成 set
