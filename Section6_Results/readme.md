## Note:
We provide the SBOM and processed data used for C123 evaluations, as well as all the code to replicate our results.

### For C1:
1. Please first run the file `ExtractInfo.py`, changing the `sboms_paths` and `out_roots` the SBOM parsing result paths to your local paths.
2. Then, change the `GroundTruth_path` in `CAC` to your local ground truth path, which we have provided in the benchmark section of Section 5; `root_path` should be set to the parsing path.
3. Update the `groundtruth_path` and `root_path` in `CAD` to the corresponding paths, where `groundtruth_path` is the dependency ground truth and `root_path` is the directory of the results parsed by `ExtractInfo.py`.

### For C2:
Please change `main_folder_path` to the path of your local C2 evaluation data.

### For C3:
The process is the same as for C1.