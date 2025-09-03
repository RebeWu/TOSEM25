package org.example;
import org.apache.commons.lang3.StringUtils;
import edu.umd.cs.findbugs.annotations.NonNull;
import edu.umd.cs.findbugs.annotations.Nullable;

public class Main {
    public static void main(String[] args) {
        System.out.println("Hello world!");
        String str = "  ";
        String numStr = "12345";
        String reverseStr = "abcdef";

        // 使用 StringUtils 检查字符串是否为空白
        boolean isEmpty = StringUtils.isBlank(str);
        System.out.println("String is blank: " + isEmpty);

        // 使用 StringUtils 反转字符串
        String reversed = StringUtils.reverse(reverseStr);
        System.out.println("Reversed string: " + reversed);

        // 使用 StringUtils 检查字符串是否是纯数字
        boolean isNumeric = StringUtils.isNumeric(numStr);
        System.out.println("String is numeric: " + isNumeric);
        // 调用函数并处理可能的 null
        String result = processString(null);
        if (result != null) {
            System.out.println(result.toUpperCase());
        } else {
            System.out.println("Processed string was null.");
        }



    }

    @Nullable
    public static String processString(@Nullable String input) {
        if (input == null) {
            return null;
        }
        // 模拟一些字符串处理
        return "Processed " + input;
    }
}