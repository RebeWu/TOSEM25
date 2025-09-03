package org.example;
import org.apache.commons.lang3.StringUtils;
public class Main {
    public static void main(String[] args) {
        // 示例字符串
        String exampleString = "Hello, Apache Commons Lang!";

        // 1. 判断字符串是否为空
        boolean isEmpty = StringUtils.isEmpty(exampleString);
        System.out.println("Is String empty? " + isEmpty);

        // 2. 判断字符串是否不为空
        boolean isNotEmpty = StringUtils.isNotEmpty(exampleString);
        System.out.println("Is String not empty? " + isNotEmpty);

        // 3. 判断字符串是否为null或空白
        boolean isBlank = StringUtils.isBlank(exampleString);
        System.out.println("Is String blank? " + isBlank);

        // 4. 判断字符串是否不为null且不为空白
        boolean isNotBlank = StringUtils.isNotBlank(exampleString);
        System.out.println("Is String not blank? " + isNotBlank);

        // 5. 截取字符串
        String substring = StringUtils.substring(exampleString, 7, 13);
        System.out.println("Substring: " + substring);

        // 6. 替换字符串中的字符
        String replacedString = StringUtils.replace(exampleString, "Apache", "Commons Lang");
        System.out.println("Replaced String: " + replacedString);

        // 7. 统计子字符串出现的次数
        int count = StringUtils.countMatches(exampleString, "o");
        System.out.println("Count of 'o': " + count);
    }
}
