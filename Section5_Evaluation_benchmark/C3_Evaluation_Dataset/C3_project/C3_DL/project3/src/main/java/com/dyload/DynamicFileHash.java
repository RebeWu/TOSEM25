package com.dyload;

import java.io.File;
import java.net.URL;
import java.net.URLClassLoader;
import java.lang.reflect.Method;
public class DynamicFileHash {
    public static void main(String[] args) throws Exception {

        // 从命令行参数获取文件路径
        String filePath = "addsadafagagaagw";

        // 使用反射调用计算 MD5 哈希值的方法
        String md5Hash = calculateHash( filePath, "MD5");
        System.out.println("MD5 Hash: " + md5Hash);
                // 使用反射调用计算 SHA-1 哈希值的方法
        String sha1Hash = calculateHash( filePath, "SHA1");
        System.out.println("SHA-1 Hash: " + sha1Hash);
                // 使用反射调用计算 SHA-256 哈希值的方法
        String sha256Hash = calculateHash( filePath, "SHA256");
        System.out.println("SHA-256 Hash: " + sha256Hash);

        try {
            URL[] urls = new URL[]{
                    new URL("file:"+"lib/jackson-core-2.15.4.jar"),
                    new URL("file:"+"lib/jackson-databind-2.15.4.jar"),
                    new URL("file:"+"lib/jackson-annotations-2.15.4.jar")
            };

            try (URLClassLoader classLoader = new URLClassLoader(urls)) {
                Class<?> cls = classLoader.loadClass("com.fasterxml.jackson.databind.ObjectMapper");
                Object mapper = cls.getDeclaredConstructor().newInstance();
                System.out.println("Jackson ObjectMapper instance created: " + mapper);
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    public static String calculateHash( String filePath, String algorithm) throws Exception {
        // 加载 Commons Codec JAR 文件
        String hash = "";
        try {
            String jarPath = "lib/commons-codec-1.15.jar";
            // 加载本地Commons Math库
            URLClassLoader classLoader = new URLClassLoader(new URL[]{new File(jarPath).toURI().toURL()});
            Class<?> digestUtilsClass = classLoader.loadClass("org.apache.commons.codec.digest.DigestUtils");
            Object digestUtils  = digestUtilsClass.newInstance();

            Method method = digestUtilsClass.getMethod(algorithm.toLowerCase() + "Hex", String.class);
            hash = (String) method.invoke(digestUtils, filePath);

            
            // 关闭类加载器
            classLoader.close();
        } catch ( Exception e) {
            e.printStackTrace();
        }

        return hash;
    }

}
