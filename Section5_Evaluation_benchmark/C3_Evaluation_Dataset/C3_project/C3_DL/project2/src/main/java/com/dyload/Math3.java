package com.dyload;

import java.io.IOException;
import java.io.File;
import java.lang.reflect.Method;
import java.net.URL;
import java.net.URLClassLoader;


public class Math3 {
    public static double math3_mean(double[] data) {
        double mean = 0.0;
        try {
            // 加载本地Commons Math库
            String pathToCommonsMath = "lib/commons-math3-3.6.1.jar"; // 替换为实际路径
            URLClassLoader classLoader = new URLClassLoader(new URL[]{new File(pathToCommonsMath).toURI().toURL()});
            Class<?> statUtilsClass = classLoader.loadClass("org.apache.commons.math3.stat.StatUtils");

            // 获取静态方法 mean
            Method meanMethod = statUtilsClass.getMethod("mean", double[].class);
            mean = (Double) meanMethod.invoke(null, (Object) data);  // 调用静态方法，第一个参数为 null

            // 关闭类加载器
            classLoader.close();
        } catch (Exception e) {
            e.printStackTrace();
        }
        return mean;
    }
	
	public static void main(String[] args) throws IOException {
        double[] data = {1.0, 2.0, 3.0, 4.0, 5.0};
		double mean = math3_mean(data);
        System.out.println("Mean: " + mean);
        try {
            URL commonsIoJarUrl = new URL("file:"+"lib/commons-io-2.17.0.jar");
            try (URLClassLoader classLoader = new URLClassLoader(new URL[]{commonsIoJarUrl})) {
                Class<?> FileUtils = classLoader.loadClass("org.apache.commons.io.FileUtils");
                Method readToString = FileUtils.getMethod("readFileToString", java.io.File.class, java.nio.charset.Charset.class);

                Object result = readToString.invoke(null, new java.io.File("lib/example2.txt"), java.nio.charset.StandardCharsets.UTF_8);
                System.out.println("File contents: " + result);
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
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
	}
}
