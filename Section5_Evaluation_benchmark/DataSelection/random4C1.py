# Load the JSON file
import json
import random

with open('/Users/r5/code/decoupling240715/241103data/icse25/241024R1/ISSTA25-699/Section5_Evaluation_benchmark/DataSelection/Maven_Project_Locations.json', 'r') as file:
    projects = json.load(file).keys()

# 设置相同的随机种子
random.seed(6026)
c1_selected_projects = random.sample(projects, 274)

# 打开一个文件用于写入。如果文件不存在，将会被创建
with open("C1_Selected_Projects.txt", "w") as file:
    for item in c1_selected_projects:
        dir_name=item.replace("__","/")
        repo_url = f"https://github.com/{dir_name}.git"
        # 将每个元素写入文件，并添加换行符
        file.write(repo_url + "\n")

