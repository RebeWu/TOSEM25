class comparePackage:
    def compare_txt(self,groundtruths,component_set):
        tp = 0
        fn = 0
        fp = 0
        for groundtruth in groundtruths:
            groupid = groundtruth.split(":")[0]
            artifactid = groundtruth.split(":")[1]
            version = groundtruth.split(":")[2]
            if groupid =="null":
                #私有jar
                if version == "null":
                    flag =0
                    line_remove = ""
                    name = groupid
                    for line in component_set:
                        gav_c = line.replace(":","-")
                        if name in gav_c:
                            flag =1
                            line_remove = line
                            break
                    if flag == 1 :
                        component_set.remove(line_remove)
                        tp = tp + 1
                    else:
                        fn = fn + 1
                else:
                    flag =0
                    line_remove = ""
                    name = groupid+"-"+version
                    for line in component_set:
                        gav_c = line.replace(":","-")
                        if name in gav_c:
                            flag =1
                            line_remove = line
                            break
                    if flag == 1 :
                        component_set.remove(line_remove)
                        tp = tp + 1
                    else:
                        fn = fn + 1
            else:
                if groundtruth in component_set:
                    component_set.remove(groundtruth)
                    tp = tp + 1
                else:
                    fn = fn + 1
        fp = len(component_set)
        return tp,fn,fp


#比较树
