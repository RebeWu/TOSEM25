package org.example;

import java.io.File;
import java.lang.reflect.Method;
import java.net.URL;
import java.net.URLClassLoader;
import java.util.ArrayList;
import java.util.List;


public class JodaConvertReflectionExample {
    public static void main2() {
        try {
            // 指定包含 JAR 文件的目录
            File libDirectory = new File("lib/");
            File[] files = libDirectory.listFiles((dir, name) -> name.endsWith(".jar"));

            // 如果目录是有效的并且其中包含文件
            if (files != null && files.length > 0) {
                List<URL> urls = new ArrayList<>();
                for (File file : files) {
                    // 将每个文件的路径转换为 URL
                    urls.add(file.toURI().toURL());
                }

                // 使用 URLClassLoader 加载所有 JAR 文件
                try (URLClassLoader classLoader = new URLClassLoader(urls.toArray(new URL[0]))) {
                    // 示例：尝试加载特定类（请根据需要修改类名）
                    Class<?> clazz = classLoader.loadClass("org.apache.poi.xssf.usermodel.XSSFWorkbook");
                    System.out.println("Loaded class: " + clazz.getName());

                    // 在这里执行其他操作，如创建类的实例或调用方法
                }
            } else {
                System.out.println("No JAR files found in the directory.");
            }
        } catch (Exception e) {
            e.printStackTrace();
        }


    }
    public static void main(String[] args) throws Exception {
        try {
            // Adjust the JAR file path accordingly
            String jarFilePath = "lib/joda-convert-2.2.3.jar";
            main2();
            // Load Joda Convert JAR using URLClassLoader
            URLClassLoader classLoader = new URLClassLoader(new URL[]{new URL("file:" + jarFilePath)});
            Class<?> stringConvertClass = classLoader.loadClass("org.joda.convert.StringConvert");
            Object targetInstance = stringConvertClass.getDeclaredConstructor().newInstance();

            // Get the correct method name
            Method isConvertibleMethod = stringConvertClass.getMethod("isConvertible", Class.class);

            // Use StringConvert
            boolean result1 = (boolean) isConvertibleMethod.invoke(targetInstance, Integer.class);
            boolean result2 = (boolean) isConvertibleMethod.invoke(targetInstance, String.class);

            // Print results
            System.out.println("Is Integer convertible: " + result1);
            System.out.println("Is String convertible: " + result2);

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}