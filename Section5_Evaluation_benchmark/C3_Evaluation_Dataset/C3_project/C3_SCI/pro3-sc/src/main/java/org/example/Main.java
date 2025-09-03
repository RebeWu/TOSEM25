package org.example;

import com.google.common.collect.ImmutableMap;
import java.util.Map;

public class Main {
    public static void main(String[] args) {
        // 使用 ImmutableMap 的 Builder 创建一个不可变映射
        ImmutableMap<String, Integer> map = new ImmutableMap.Builder<String, Integer>()
                .put("one", 1)
                .put("two", 2)
                .put("three", 3)
                .build();

        // 遍历映射并打印键值对
        for (Map.Entry<String, Integer> entry : map.entrySet()) {
            System.out.println(entry.getKey() + " = " + entry.getValue());
        }
    }
}
