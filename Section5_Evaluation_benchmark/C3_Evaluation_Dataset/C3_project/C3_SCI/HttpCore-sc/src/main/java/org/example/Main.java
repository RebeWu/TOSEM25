package org.example;

import org.apache.commons.text.CaseUtils;

public class Main {
    public static void main(String[] args) {
        // 示例：使用 Commons Text 进行字符串格式化
        String inputString = "helloWorld";
        String formattedString = CaseUtils.toCamelCase(inputString, false, '_');

        // 输出结果
        System.out.println("Original String: " + inputString);
        System.out.println("Formatted String: " + formattedString);
    }
}
