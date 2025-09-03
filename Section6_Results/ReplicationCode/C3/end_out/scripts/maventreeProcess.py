import json
import os
import re
import sys

pythonpath = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
print(pythonpath) 
sys .path .insert(0,pythonpath)
sys.path.append(os.path.abspath(os.path.join(sys.path[0], '..')))


# from .Stack import Stack

class Stack:
    def __init__(self):
        self.items = []  # 使用列表作为堆栈的存储结构

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)  # 添加元素到堆栈顶部

    def pop(self):
        if not self.is_empty():
            return self.items.pop()  # 从堆栈顶部移除元素
        else:
            raise IndexError("pop from an empty stack")

    def peek(self):
        if not self.is_empty():
            return self.items[-1]  # 查看堆栈顶部元素，不移除
        else:
            raise IndexError("peek from an empty stack")

    def size(self):
        return len(self.items)  # 返回堆栈的大小


class maventreeProcess:
    def __init__(self, input_path, output_path):
        self.input_path = input_path
        self.output_path = output_path
        self.all_components=set()
        self.tuple_sbom=tuple()
        self.omitted_edges=[]
        self.omitted_txt=[]
# 依赖关系提取思路
# 根据包前的”|“数标记深度，利用堆栈实现
#
# 如果当前的深度高于记录深度，则读栈顶得到father_component，记录依赖关系，入栈，并更新记录深度
# 如果等于，则出栈，读栈顶得到father_component，记录依赖关系，新的依赖入栈，深度不变
# 如果小于，出栈至当前的深度高于记录深度，读栈顶得到father_component，记录依赖关系，入栈，并更新记录深度
#
# ==》使当前深度高于栈顶深度，读栈顶得到father_component，记录依赖关系，入栈，并更新记录深度

    def process_maventree_txt(self):
        tree_components=[]#依赖树中的依赖包
        tree_edges = []#依赖树中的依赖关系
        #读取文档
        print(self.input_path)
        with open(self.input_path, 'r') as file:
            maventree_text = file.read()
        #加入根节点
        tree_components.append("project:version")
        #正则表达式
        lines = maventree_text.split('\n')
        pattern_start="^\[INFO\] --- maven-dependency-plugin:.*:tree \(default-cli\) @.*---$"
        pattern_end = "\[INFO\] ------------------------------------------------------------------------"
        pattern_delete1 = r'^\[INFO\](\s*\|)*\s*(\+\- |\\\- )*'
        pattern_delete2 = r'(\(.*\))*'
        # pattern_end2 = "\[INFO\] -------------------------<.*>--------------------------"
        flag="false" #是否开始读取
        flag_start ="false"#是否是jar包
        flag_omitted = "false"#是否是隐藏依赖包


        #提取版本
        # repair
        version_infos={}
        for line in lines:
            if "[INFO] BUILD SUCCESS" in line:
                break
            if "[INFO] Finished at:" in line:
                break
            if "[INFO]" not in line:
                continue
            if line=="[INFO] Verbose not supported since maven-dependency-plugin 3.0":
                continue
            if ": checking for updates from" in line:
                continue
            if re.match(pattern_start,line):
                continue
            
            component=re.sub(pattern_delete1, '', line)
            component = re.sub(pattern_delete2, '', component)
            parts = re.split(':', component)
            if flag =="true" and re.match(pattern_end,line):
                #匹配到结束正则
                flag = "false"
                version_infos[version_name]=verison_info
                #多个jar
                continue
            if len(parts) <4:
                # 非组件部分
                continue
            if (flag == "false" and ("+- " not in line and "\-" not in line and len(parts) == 4) ) :
                #匹配到开始
                # print(line)
                flag="true"
                flag_start="true"
                depth_father = 0
                verison_info={}
            elif flag =="true" and re.match(pattern_end,line):
                #匹配到结束正则
                flag = "false"
                version_infos[version_name]=verison_info
                #多个jar
                continue
            elif flag =="true" and ("+- " not in line and "\-" not in line and len(parts) == 4):
                # 未结束状态下出现开始
                # print(line)

                version_infos[version_name]=verison_info
                flag="true"
                flag_start="true"
                depth_father = 0
                verison_info={}  
            if flag =="true" and flag_start == "true":
                #加入开始的jar
                #删除干扰信息
                component=re.sub(pattern_delete1, '', line)
                component = re.sub(pattern_delete2, '', component)
                #解析获取依赖包信息
                parts = re.split(r'[:\s]+', component)
                if len(parts) <2:
                    continue
                flag_start = "false"
                version_name = parts[1]
                continue
            if flag_start=="false" and flag == "true":
                #开始逐条读取依赖
                component=re.sub(pattern_delete1, '', line)
                #处理原来需要隐藏的依赖，加入依赖树&标记，便于后续发现该依赖包是隐藏依赖树
                #判断是否是隐藏依赖-判断是否是版本冲突
                if component.startswith("("):
                    continue
                else:
                    component = re.sub(pattern_delete2, '', component).strip()
                    parts = re.split(r'[:\s]+', component)
                    if len(parts) <3:
                        flag = "false"
                        print("kkkkkkkkkkkkkkk")
                        version_infos[version_name] = verison_info
                        continue
                    if (parts[0] + parts[1] not in verison_info):
                        verison_info[parts[0] + parts[1]] = parts[-2]
        # version_infos={}
        # for line in lines:
            
        #     if "[INFO]" not in line:
        #         continue
        #     if re.match(pattern_start,line):
        #         print(line)
        #         #匹配到开始正则
        #         flag="true"
        #         flag_start="true"
        #         depth_father = 0

        #         verison_info={}

        #         continue
        #     elif flag =="true" and (re.match(pattern_end,line) or re.match(pattern_end2,line)):
        #         #匹配到结束正则
        #         flag = "false"
        #         version_infos[version_name]=verison_info
        #         #多个jar
        #         continue
        #     if flag =="true" and flag_start == "true":
        #         if line=="[INFO] Verbose not supported since maven-dependency-plugin 3.0":
        #             continue
        #         if ": checking for updates from" in line:
        #             continue

        #         #加入开始的jar
        #         #删除干扰信息
        #         component=re.sub(pattern_delete1, '', line)
        #         component = re.sub(pattern_delete2, '', component)
        #         #解析获取依赖包信息
        #         parts = re.split(r'[:\s]+', component)
        #         if len(parts) <2:
        #             continue
        #         flag_start = "false"
        #         version_name = parts[1]
        #         continue
        #     if flag_start=="false" and flag == "true":
        #         #开始逐条读取依赖
        #         component=re.sub(pattern_delete1, '', line)
        #         #处理原来需要隐藏的依赖，加入依赖树&标记，便于后续发现该依赖包是隐藏依赖树
        #         #判断是否是隐藏依赖-判断是否是版本冲突
        #         if component.startswith("("):
        #             continue
        #         else:
        #             component = re.sub(pattern_delete2, '', component).strip()
        #             parts = re.split(r'[:\s]+', component)
        #             if len(parts) <3:
        #                 flag = "false"
        #                 version_infos[version_name] = verison_info
        #                 continue
        #             if (parts[0] + parts[1] not in verison_info):
        #                 verison_info[parts[0] + parts[1]] = parts[-2]

        flag="false" #是否开始读取
        flag_start ="false"#是否是jar包
        flag_omitted = "false"#是否是隐藏依赖包

        for line in lines:
            if "[INFO] BUILD SUCCESS" in line:
                break
            if "[INFO] Finished at:" in line:
                break
            if "[INFO]" not in line:
                continue
            if line=="[INFO] Verbose not supported since maven-dependency-plugin 3.0":
                continue
            if ": checking for updates from" in line:
                continue
            if re.match(pattern_start,line):
                continue
            component=re.sub(pattern_delete1, '', line)
            component = re.sub(pattern_delete2, '', component)
            parts = re.split(':', component)
            if flag =="true" and re.match(pattern_end,line):
                #匹配到结束正则
                flag = "false"
                version_infos[version_name]=verison_info
                #多个jar
                continue
            if len(parts) <4:
                # 非组件部分
                continue
            if flag == "false" and ("+- " not in line and "\-" not in line and len(parts) == 4) :
                #匹配到开始
                flag="true"
                flag_start="true"
                depth_father = 0
                stack_father_component = Stack()
                stack_father_component.push("project:version")
                # dict_name = line.split("@")[1].strip("- ")
            elif flag =="true" and (re.match(pattern_end,line) ):
                #匹配到结束正则
                flag = "false"
                #多个jar
                continue
            elif flag =="true" and ("+- " not in line and "\-" not in line and len(parts) == 4):
                # 未结束状态下出现开始
                flag="true"
                flag_start="true"
                depth_father = 0
                stack_father_component = Stack()
                stack_father_component.push("project:version")

            if flag =="true" and flag_start == "true":
                #加入开始的jar
                #删除干扰信息
                print(line)
                component=re.sub(pattern_delete1, '', line)
                component = re.sub(pattern_delete2, '', component)

                #解析获取依赖包信息
                parts = re.split(r'[:\s]+', component)
                if len(parts) <2:
                    continue
                self.all_components.add(parts[0] + ":" + parts[1] + ":" + parts[-1])
                flag_start = "false"
                version_name=parts[1]
                version_info = version_infos[version_name]
                tree_component=parts[0] + ":" + parts[1] + ":" + parts[-1]
                #加入项目和生成jar包关系
                father_component = stack_father_component.peek()
                tree_components.append(tree_component)
                edge = (father_component.lower(), tree_component.lower())
                tree_edges.append(edge)
                stack_father_component.push(tree_component)
                depth_father=0
                continue
            if flag_start=="false" and flag == "true":
                #开始逐条读取依赖
                component=re.sub(pattern_delete1, '', line)
                #处理原来需要隐藏的依赖，加入依赖树&标记，便于后续发现该依赖包是隐藏依赖树
                #判断是否是隐藏依赖-判断是否是版本冲突
                if component.startswith("("):
                    component_1 = component[1:]
                    component_2 = re.sub(r'\)$', '', component_1)
                    component = component_2.split(' - ')[0].strip()
                    flag_omitted="true"
                    omitted_txt=component_2.split(' - ')[1].strip()
                    self.omitted_txt.append(omitted_txt)
                    conflict_str="omitted for conflict with"
                    if conflict_str in omitted_txt:
                        version_pattern = r'omitted for conflict with ([^\s)]+)'  # 匹配 "omitted for conflict with " 后面的任意非空格非右括号字符序列
                        version = re.search(version_pattern, omitted_txt).group(1)
                        component = re.sub(pattern_delete2, '', component).strip()

                        parts = re.split(r'[:\s]+', component)
                        if len(parts) <3:
                            flag = "false"
                            continue
                        if (parts[0]+parts[1] not in version_info):
                            version_info[parts[0]+parts[1]]=version
                        else:
                            version=version_info[parts[0]+parts[1]]
                        self.all_components.add(parts[0] + ":" + parts[1] + ":" +version)
                        # 提取依赖关系
                        tree_component = (parts[0] + ":" + parts[1] + ":" + version)
                    else:
                        component = re.sub(pattern_delete2, '', component).strip()
                        parts = re.split(r'[:\s]+', component)
                        if len(parts) < 3:
                            flag = "false"
                            continue
                        if (parts[0]+parts[1] not in version_info):
                            version_info[parts[0]+parts[1]]=parts[-2]
                            version = parts[-2]
                        else:
                            version=version_info[parts[0]+parts[1]]
                        self.all_components.add(parts[0] + ":" + parts[1] + ":" + version)
                        # 提取依赖关系
                        tree_component = (parts[0] + ":" + parts[1] + ":" + version)
                else:
                    component = re.sub(pattern_delete2, '', component).strip()
                    parts = re.split(r'[:\s]+', component)
                    if len(parts) <3:
                        flag = "false"
                        continue
                    version = parts[-2]

                    self.all_components.add(parts[0] + ":" + parts[1] + ":" + version)
                    # 提取依赖关系
                    tree_component = (parts[0] + ":" + parts[1] + ":" + version)
                #修复 maventree中存在缺少|情况

                component_depth_str=re.search(pattern_delete1, line).group()
                component_depth_str = re.sub(r' {3}', '  |', component_depth_str)
                component_depth=component_depth_str.count("|")+1

                #修复隐藏的依赖包格式

                while(1):
                    if stack_father_component.is_empty():
                        print("error:The stack was initially empty ")
                        sys.exit()
                    if depth_father<component_depth:
                        break
                    else:
                        depth_father-=1
                        stack_father_component.pop()
                        if stack_father_component.is_empty():
                            print("error:stack_father_component.pop()")
                            sys.exit()
                #当前的深度高于记录深度，则读栈顶得到father_component，记录依赖关系，入栈，并更新记录深度
                if depth_father<component_depth-1:
                    print("error:depth_father<component_depth-1")
                    sys.exit()

                father_component=stack_father_component.peek()
                tree_components.append(tree_component)
                edge = (father_component.lower(), tree_component.lower())
                tree_edges.append(edge)

                if flag_omitted=="true":
                    self.omitted_edges.append(edge)
                    flag_omitted="false"
                stack_father_component.push(tree_component)
                depth_father += 1
        self.tuple_sbom = (tree_components, tree_edges)
        return self.all_components,self.tuple_sbom

    def save_to_tree(self):
        list2_strings = [f"{item[0].lower()}, {item[1].lower()}" for item in self.tuple_sbom[1]]

        data_dict = {
            "dependencies": list2_strings
        }
        with open(self.output_path + "/maventree-data.json", "w",newline="", encoding='utf-8') as json_file:
            json.dump(data_dict, json_file,indent=4,ensure_ascii=False)



    def save_to_file(self):
        with open(self.output_path + "/maventree-out-" + str(len(self.all_components)) + "-compare.txt", 'w') as output_file:
            for dependency in self.all_components:
                output_file.write("%s\n" % dependency.lower())
        print("依赖项已经保存到指定路径的txt文件中。")
    #
    # def read_to_tree(self,json_file_path):
    #     with open(json_file_path, 'r', encoding='utf-8') as json_file:
    #         data_dict = json.load(json_file)
    #
    #     components = data_dict.get('components', [])
    #     dependencies = data_dict.get('dependencies', [])
    #
    #     # 将读取到的数据重新构建为二元组
    #     self.tuple_sbom = (components, dependencies)

    # def save_to_omitted(self):
    #     with open(self.output_path + "\\maventree-out-omitted.txt", 'w') as output_file:
    #         if len(self.omitted_edges)!=len(self.omitted_txt):
    #             print("error:omitted can't save because of different lengths")
    #         for edge, txt in zip(self.omitted_edges, self.omitted_txt):
    #             output_file.write(f"Edge: {edge}, Text: {txt}\n")
    #
#
#
# if __name__ == '__main__':
#     #输入maventree.log和输出目录
#
#     maventree_path = r"E:\git_commits\save-sbom\SBOM-save\project_out\apollo\tmp\maventree_repair.log"
#     unused_pacakage_path=r"E:\git_commits\save-sbom\SBOM-save\project_out\apollo\tmp\unused_package.json"
#     output_path = r"E:\git_commits\save-sbom\SBOM-save\project_out\apollo"
#     maventree = maventreeProcess(maventree_path, output_path,unused_pacakage_path)
#     maventree_components, tuple_maventree = maventree.process_maventree_txt()
#     maventree.save_to_file()
#     maventree.save_to_tree()
#     maventree.save_to_omitted()
