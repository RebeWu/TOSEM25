import os
import numpy as np
import pandas as pd

# 设置文件夹路径
main_folder_path = '/your_evaluation_path/C2_Evaluation_Data'

# 初始化一个空的DataFrame
combined_df = pd.DataFrame()

# 遍历主文件夹
for root, dirs, files in os.walk(main_folder_path):
    for file in files:
        # 检查文件是否为.npy文件
        
        if file.endswith(".npy") :

            file_path = os.path.join(root, file)
            
            # 从.npy文件中加载字典数据
            data_dict = np.load(file_path, allow_pickle=True).item()
            
            # 将字典转换为DataFrame并添加到合并的数据中
            df = pd.DataFrame.from_dict(data_dict, orient='index').T
            combined_df = pd.concat([combined_df, df], ignore_index=True)

# 显示合并后的DataFrame
print(combined_df)
combined_df.to_csv("C2_TIME.csv", index=False)

result_df = combined_df[['Maven tree', 'cdxgen',  'syft', 'trivy', 'Sbom-tool', 'spdx-sbom', 'owasp']].mean()

# 显示平均值结果DataFrame
print(result_df)
