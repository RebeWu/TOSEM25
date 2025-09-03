allready_projects=[]
with open("C1_BTI_Projects.txt", "r") as file:
    for line in file:
        # Remove newline characters and add to the list
        allready_projects.append(line.strip())
import random

# 设置随机种子以确保结果可重复
random.seed(123)

random_numbers = random.sample(allready_projects, 10)

# 输出结果
print(random_numbers)

# 打开一个文件用于写入。如果文件不存在，将会被创建
with open("C3_BTI_10.txt", "w") as file:
    for item in random_numbers:
        # 将每个元素写入文件，并添加换行符
        file.write(item + "\n")