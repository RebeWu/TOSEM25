import re
import sys

#修复由于编码问题而导致的compile信息乱码
class maventreeRepair:
    def __init__(self, input_path, output_path):
        self.input_path = input_path
        self.output_path = output_path

    def repair_text(self):
        with open(self.input_path, 'r') as file:
            raw_text = file.read()

        cleaned_text = re.sub(r'\033\[[0-9;]+m', '', raw_text)
        cleaned_text = re.sub(r'\033\[m', '', cleaned_text)

        with open(self.output_path, 'w', encoding='utf-8') as file:
            file.write(cleaned_text)

