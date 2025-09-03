package org.example;
import java.lang.reflect.Method;
import java.net.URL;
import java.net.URLClassLoader;
import java.util.Arrays;
import java.util.List;
import java.lang.reflect.Method;
import java.net.URL;
import java.net.URLClassLoader;

public class JarLoaderAndInvoker {
    public static void main(String[] args) {
        try {
            // JAR 文件路径
//            "/Users/r5/code/java-sc/pro1-dy/src/main/java/org/example/commons-lang3-3.12.0.jar",
//                    "/Users/r5/code/java-sc/pro1-dy/src/main/java/org/example/guava-31.0.1-jre.jar",
//                    "/Users/r5/code/java-sc/pro1-dy/src/main/java/org/example/junit-jupiter-engine-5.7.2.jar",
            URL[] urls = new URL[]{
                    new URL("file:"+"lib/commons-lang3-3.12.0.jar"), // 替换为实际的路径
                    new URL("file:"+"lib/junit-jupiter-engine-5.7.2.jar"), // 替换为实际的路径
            };

            // 创建 URLClassLoader
            try (URLClassLoader classLoader = new URLClassLoader(urls)) {
                // 使用 Apache Commons Lang
                Class<?> stringUtilsClass = classLoader.loadClass("org.apache.commons.lang3.StringUtils");
                Method reverseMethod = stringUtilsClass.getDeclaredMethod("reverse", String.class);
                String original = "hello";
                String reversed = (String) reverseMethod.invoke(null, original);
                System.out.println("Reversed string: " + reversed);


            }
        } catch (Exception e) {
            e.printStackTrace();
        }

        try {
            URL jarUrl = new URL("file:"+"lib/guava-31.0-jre.jar"); // 替换为实际的路径
            try (URLClassLoader classLoader = new URLClassLoader(new URL[]{jarUrl})) {
                // 加载 Joiner 类
                Class<?> joinerClass = classLoader.loadClass("com.google.common.base.Joiner");

                // 获取 Joiner.on 方法并创建 Joiner 实例
                Method onMethod = joinerClass.getMethod("on", String.class);
                Object joinerInstance = onMethod.invoke(null, ", ");

                // 获取 skipNulls 方法并调用
                Method skipNullsMethod = joinerClass.getMethod("skipNulls");
                joinerInstance = skipNullsMethod.invoke(joinerInstance); // 更新实例以跳过 null 值

                // 调用 Joiner.join 方法
                Method joinMethod = joinerClass.getMethod("join", Object[].class);
                Object result = joinMethod.invoke(joinerInstance, (Object) new Object[]{"Hello", "World", "Guava"});
                System.out.println("Joined string: " + result);
            }
        } catch (Exception e) {
            e.printStackTrace();
        }




    }

}
