package org.example;

import org.apache.commons.io.FileUtils;
import org.apache.commons.io.IOUtils;

import java.io.File;
import java.io.IOException;
import java.net.URL;
import java.nio.charset.StandardCharsets;

public class CommonsIOExample {

    public static void main(String[] args) {
        // 示例：拷贝文件
        File sourceFile = new File("source.txt");
        File destinationFile = new File("destination.txt");

        try {
            FileUtils.copyFile(sourceFile, destinationFile);
            System.out.println("文件拷贝成功！");
        } catch (IOException e) {
            e.printStackTrace();
        }

        // 示例：读取URL内容并写入文件
        String url = "https://www.example.com";
        File outputFile = new File("output.html");

        try {
            String content = IOUtils.toString(new URL(url), StandardCharsets.UTF_8);
            FileUtils.writeStringToFile(outputFile, content, StandardCharsets.UTF_8);
            System.out.println("从URL读取内容并写入文件成功！");
        } catch (IOException e) {
            e.printStackTrace();
        }

        // 示例：列出目录下的文件
        File directory = new File("/path/to/directory");
        File[] files = directory.listFiles();
        if (files != null) {
            for (File file : files) {
                System.out.println("文件名：" + file.getName());
            }
        }
    }
}
