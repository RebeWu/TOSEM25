package com.dyload;

import java.io.File;
import java.lang.reflect.Constructor;
import java.lang.reflect.Method;
import java.net.URL;
import java.net.URLClassLoader;
import java.text.SimpleDateFormat;
import java.util.Date;
//java -javaagent:./artifact-1.0-SNAPSHOT.jar -jar ./target/xnx3-2.3.jar 2000-10-18
public class DynamicChineseDate {
    public static void main(String[] args) {
        try {
            // 检查命令行参数是否提供日期
            if (args.length < 1) {
                System.out.println("Usage: java DynamicChineseDate yyyy-MM-dd");
                return;
            }

            // 获取命令行参数中的日期
            String dateString = args[0];

            String hutoolJarPath = "lib/hutool-core-5.8.16.jar"; // Hutool库的JAR文件路径
            URLClassLoader classLoader = new URLClassLoader(new URL[]{new File(hutoolJarPath).toURI().toURL()});
            Class<?> chineseDateClass = classLoader.loadClass("cn.hutool.core.date.ChineseDate");


            // 获取ChineseDate类的构造方法 ChineseDate(int chineseYear, int chineseMonth, int chineseDay)
            Constructor<?> constructor = chineseDateClass.getConstructor(int.class, int.class, int.class);

            // 解析日期字符串为年月日
            SimpleDateFormat dateFormat = new SimpleDateFormat("yyyy-MM-dd");
            Date date = dateFormat.parse(dateString);

            // 获取公历年月日
            int gyear = date.getYear() + 1900;
            int gmonth = date.getMonth() + 1;
            int gday = date.getDate();

            // 构造ChineseDate对象
            Object chineseDate = constructor.newInstance(gyear, gmonth, gday);

            // 使用反射调用getCyclicalYMD方法获取天干地支
            Method getCyclicalYMDMethod = chineseDateClass.getMethod("getCyclicalYMD");
            String cyclicalYMD = (String) getCyclicalYMDMethod.invoke(chineseDate);


            // 输出结果
            System.out.println(dateString + " 对应的天干地支是：" + cyclicalYMD);
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
