nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# 格式：先在右边写你的预测，全部写完再运行
print("a)", nums[2:5])        # 预测:a)1234
print("b)", nums[-3:])        # 预测:b)789
print("c)", nums[::3])        # 预测:c)0369
print("d)", nums[::-1])       # 预测:d)9876543210
print("e)", nums[1:8:2])      # 预测:e)02468
print("f)", nums[100:])       # 预测:f)9
print("g)", nums[5:2])        # 预测:g)[]
print("h)", nums[-1:-4:-1])   # 预测:h)9876