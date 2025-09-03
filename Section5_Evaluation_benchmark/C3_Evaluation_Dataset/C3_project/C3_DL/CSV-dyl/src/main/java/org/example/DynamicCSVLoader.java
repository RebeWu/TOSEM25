package org.example;

import java.io.FileReader;
import java.io.Reader;
import java.lang.reflect.Method;
import java.net.URL;
import java.net.URLClassLoader;

public class DynamicCSVLoader {
public static void testhttp(){
    try {
        // JAR 文件路径
        URL[] urls = new URL[]{
                new URL("file:" + "lib/httpcore-4.4.13.jar"),
                new URL("file:" + "lib/httpclient-4.5.13.jar"),
                new URL("file:" + "lib/commons-logging-1.2.jar"),
                new URL("file:" + "lib/commons-codec-1.11.jar")
        };
        try (URLClassLoader classLoader = new URLClassLoader(urls)) {
            Class<?> httpClientClass = classLoader.loadClass("org.apache.http.impl.client.CloseableHttpClient");
            Class<?> httpClientBuilderClass = classLoader.loadClass("org.apache.http.impl.client.HttpClients");
            Method createDefault = httpClientBuilderClass.getMethod("createDefault");
            Object httpClient = createDefault.invoke(null);
            System.out.println("HttpClient instance created: " + httpClient);
        }
    } catch (Exception e) {
        e.printStackTrace();
    }
}
    public static void main(String[] args) throws Exception {
        // 设置CSV文件路径
        String csvFilePath = "./src/main/java/org/apache#flink#9974#after.csv";
        testhttp();
        // 动态加载Apache Commons CSV库new URLClassLoader(new URL[]{new URL("file:" + jarPath)});
//        URL commonsCsvURL = new URL("lib/commons-csv-1.10.0.jar"); // 请替换为实际的路径和版本
        String jarPath = "lib/commons-csv-1.10.0.jar";
        URLClassLoader classLoader = new URLClassLoader(new URL[]{new URL("file:" + jarPath)});;
        Class<?> csvFormatClass = classLoader.loadClass("org.apache.commons.csv.CSVFormat");
        Class<?> csvParserClass = classLoader.loadClass("org.apache.commons.csv.CSVParser");
// 直接获取CSVFormat.DEFAULT和CSVParser.parse方法
        Object csvFormat = csvFormatClass.getField("DEFAULT").get(null);
        Method parseMethod = csvParserClass.getMethod("parse", Reader.class, csvFormatClass);

        // 调用CSVParser.parse方法
        Object csvParser = parseMethod.invoke(null, new FileReader(csvFilePath), csvFormat);

        // 处理CSV文件
        Method getRecordsMethod = csvParserClass.getMethod("getRecords");
        Object records = getRecordsMethod.invoke(csvParser);

        // 处理CSV记录
        for (Object record : (Iterable<?>) records) {
            // 处理每一行的数据
            System.out.println(record);
        }

        // 关闭资源
        classLoader.close();
    }
}