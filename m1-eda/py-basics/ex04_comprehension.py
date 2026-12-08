nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# 步骤 1：用推导式生成 [0, 2, 4, ... 18]（每个数 ×2）
r1=[x*2 for x in nums]
print(r1)
# 步骤 2：用推导式筛出所有偶数
r2=[x for x in nums if x% 2 == 0]
print(r2)
# 步骤 3：用推导式把偶数 ×2、奇数变成 -1（注意 if-else 要在 for 前面）
r3=[x if x % 2 == 0 else -1 for x in nums]
print(r3)

words = ["the", "quick", "brown", "fox", "jumps", "over", "the", "lazy", "dog", "the", "fox"]

# 步骤 4：用 dict 推导式统计词频
#   提示：遍历 set(words) 去重，值用 words.count(w)
#   写法：{w: words.count(w) for w in set(words)}
#   ⚠️ 跑通后想一想：为什么 words.count() 对大数据会慢？
r4={w: words.count(w) for w in set (words)}
print(r4)
# 步骤 5：用 enumerate 打印 "序号. 单词"（从 1 开始）
for i,x in enumerate(words,start=1):
    print(i,x)
# 步骤 6：用 zip 把 words 和它的长度配对打印
lens=[len(x) for x in words]

for i,j in zip(words,lens):
    print(f"{i}有{j}个字母")

