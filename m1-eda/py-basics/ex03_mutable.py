# ========== 实验 1：直接赋值（不是复制） ==========
a = [1, 2, 3]          # list 字面量
b = a                  # 赋值：b 和 a 指向同一个 list（不是复制！）
b.append(4)            # list 的方法：在末尾加一个元素，原地修改，返回 None
print("a =", a)        # 预测: [1,2,3,4]
print("b =", b)        # 预测: [1,2,3,4]

# ========== 实验 2：用 copy 真复制 ==========
c = [1, 2, 3]
d = c.copy()           # list 的方法：返回一个新列表（内容是 c 的副本）
d.append(4)
print("c =", c)        # 预测: [1,2,3]
print("d =", d)        # 预测: [1,2,3,4]

# ========== 实验 3：is 判断是不是同一个对象 ==========
print("a is b ?", a is b)     # 预测: True
print("c is d ?", c is d)     # 预测: false

# ========== 实验 4：字符串是不可变的 ==========
x = "hello"
y = x
y = y + " world"       # 注意：这不是"改 x"，是新建了字符串再赋给 y
print("x =", x)        # 预测: hello
print("y =", y)        # 预测: hello world

# ========== 实验 5：tuple 不能改 ==========
t = (1, 2, 3)          # tuple 字面量（圆括号）
print("t[0] =", t[0])  # 能取值
t.append(4)          # ← 取消注释，看报什么错（应该是 AttributeError）