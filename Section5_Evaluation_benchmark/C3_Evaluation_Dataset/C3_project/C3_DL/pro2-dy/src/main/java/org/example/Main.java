package org.example;

import java.net.URL;
import java.net.URLClassLoader;
import java.lang.reflect.Method;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        System.out.println("Hello world!");
        try {
            // Joda-Time JAR 文件路径
            URL jodaTimeJarUrl = new URL("file:"+"lib/joda-time-2.13.0.jar"); // 确保路径是正确的

            // 使用 URLClassLoader 加载 JAR 文件
            try (URLClassLoader classLoader = new URLClassLoader(new URL[]{jodaTimeJarUrl})) {
                // 加载 Joda-Time 的 DateTime 类
                Class<?> dateTimeClass = classLoader.loadClass("org.joda.time.DateTime");

                // 创建 DateTime 实例
                Object dateTimeInstance = dateTimeClass.getDeclaredConstructor().newInstance();

                // 使用 DateTime 的方法
                Method plusDaysMethod = dateTimeClass.getMethod("plusDays", int.class);
                Object newDateTimeInstance = plusDaysMethod.invoke(dateTimeInstance, 10);

                // 打印结果
                Method toStringMethod = dateTimeClass.getMethod("toString");
                System.out.println("Current DateTime: " + toStringMethod.invoke(dateTimeInstance));
                System.out.println("DateTime plus 10 days: " + toStringMethod.invoke(newDateTimeInstance));
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
        try {
            URL commonsIoJarUrl = new URL("file:"+"lib/commons-io-2.17.0.jar");
            try (URLClassLoader classLoader = new URLClassLoader(new URL[]{commonsIoJarUrl})) {
                Class<?> FileUtils = classLoader.loadClass("org.apache.commons.io.FileUtils");
                Method readToString = FileUtils.getMethod("readFileToString", java.io.File.class, java.nio.charset.Charset.class);

                Object result = readToString.invoke(null, new java.io.File("lib/example.txt"), java.nio.charset.StandardCharsets.UTF_8);
                System.out.println("File contents: " + result);
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
        try {
            URL guavaJarUrl = new URL("file:"+"lib/guava-31.0-jre.jar");
            try (URLClassLoader classLoader = new URLClassLoader(new URL[]{guavaJarUrl})) {
                Class<?> immutableListClass = classLoader.loadClass("com.google.common.collect.ImmutableList");

                // 此处尝试获取无参数的of方法
                Method ofMethod = immutableListClass.getMethod("of");

                // 无参数调用，返回一个空的不可变列表
                List<?> immutableList = (List<?>) ofMethod.invoke(null);

            }
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
