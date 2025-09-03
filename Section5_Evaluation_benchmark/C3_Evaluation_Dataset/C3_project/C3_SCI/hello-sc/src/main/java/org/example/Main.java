package org.example;
import org.apache.commons.codec.digest.DigestUtils;
import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.nodes.Element;
import org.jsoup.select.Elements;

import java.io.IOException;

public class Main {
    public static void main(String[] args) {
        // 待哈希计算的字符串
        String inputString = "Hello, World!";

        // 使用 Apache Commons Codec 计算MD5、SHA-256和SHA-512哈希值
        String md5Hash = DigestUtils.md5Hex(inputString);
        String sha256Hash = DigestUtils.sha256Hex(inputString);
        String sha512Hash = DigestUtils.sha512Hex(inputString);

//        // 使用 Guava 计算 Murmur3 128-bit 哈希值
//        String murmur3Hash = Hashing.murmur3_128().hashString(inputString, StandardCharsets.UTF_8).toString();
//
//        // // 使用 Bouncy Castle 计算 SHA3-256 哈希值
//        // String sha3_256Hash = new SHA3.Digest256().digest(inputString.getBytes(StandardCharsets.UTF_8)).toString();
//
//        // // 使用 Bouncy Castle 计算 SHA3-512 哈希值
//        // String sha3_512Hash = new SHA3.Digest512().digest(inputString.getBytes(StandardCharsets.UTF_8)).toString();
//
//        // // 使用 Apache Commons Lang3 进行字符串格式化输出
//        // System.out.println(StringUtils.center("Hash Results", 50, "-"));
        System.out.println("MD5 Hash:       " + md5Hash);
        System.out.println("SHA-256 Hash:   " + sha256Hash);
        System.out.println("SHA-512 Hash:   " + sha512Hash);
//        // System.out.println("Murmur3 Hash:   " + murmur3Hash);
//        // System.out.println("SHA3-256 Hash:  " + sha3_256Hash);
//        // System.out.println("SHA3-512 Hash:  " + sha3_512Hash);
//        // System.out.println(StringUtils.center("End", 50, "-"));

        try {
            // 解析HTML
            Document doc = Jsoup.connect("https://baidu.com").get();

            // 获取所有链接
            Elements links = doc.select("a[href]");
            for (Element link : links) {
                System.out.println(link.attr("href"));
            }
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}