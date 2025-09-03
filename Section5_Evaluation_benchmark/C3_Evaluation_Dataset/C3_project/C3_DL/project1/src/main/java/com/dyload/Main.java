package com.dyload;

import java.io.IOException;
import java.awt.*;
import java.awt.image.BufferedImage;
import java.io.File;
import java.io.UnsupportedEncodingException;
import java.lang.reflect.Method;
import java.net.URL;
import java.net.URLClassLoader;


public class Main {
    public static void test(){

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
    public static void main(String[] args) throws IOException {
        test();
        BufferedImage bi = createQRCoder("http://saizhuo.wang.market");
    }
	public static BufferedImage createQRCoder(String content) {
        String jarFilePath = "lib/QRCode_swetake-3.0.0.jar";

        // 创建URLClassLoader，加载指定的JAR文件
        try {
            // 创建URLClassLoader，加载指定的JAR文件
            URLClassLoader classLoader = new URLClassLoader(new URL[]{new File(jarFilePath).toURI().toURL()});

        // 加载Qrcode类
            Class<?> qrcodeClass = classLoader.loadClass("com.swetake.util.Qrcode");
            // 创建Qrcode实例
            Object qrcodeInstance  = qrcodeClass.newInstance();
            int size = 90;
    //		Qrcode testQrcode =new Qrcode();
            Method setQrcodeErrorCorrect = qrcodeClass.getMethod("setQrcodeErrorCorrect", char.class);
            setQrcodeErrorCorrect.invoke(qrcodeInstance, 'M');
            Method setQrcodeEncodeMode = qrcodeClass.getMethod("setQrcodeEncodeMode", char.class);
            setQrcodeEncodeMode.invoke(qrcodeInstance, 'B');
            Method setQrcodeVersion = qrcodeClass.getMethod("setQrcodeVersion", int.class);
            setQrcodeVersion.invoke(qrcodeInstance, 7);


            String testString = content;
            byte[] d = null;
            try {
                d = testString.getBytes("utf-8");
            } catch (UnsupportedEncodingException e) {
                // TODO Auto-generated catch block
                e.printStackTrace();
            }
            BufferedImage bi = new BufferedImage(size, size, BufferedImage.TYPE_BYTE_BINARY);
            Graphics2D g = bi.createGraphics();
            g.setBackground(Color.WHITE);
            g.clearRect(0, 0, size, size);
            g.setColor(Color.BLACK);
            if (d.length>0 && d.length <120){
                Method calQrcode = qrcodeClass.getMethod("calQrcode", byte[].class);
                Object result = calQrcode.invoke(qrcodeInstance, d);

    // 将 Object 类型的数组转换为 boolean[][] 类型
                boolean[][] s = (boolean[][]) result;
    //            boolean[][] s = testQrcode.calQrcode(d);
                for (int i=0;i<s.length;i++){
                    for (int j=0;j<s.length;j++){
                        if (s[j][i]) {
                            g.fillRect(j*2,i*2,2,2);
                        }
                    }
                }
            }
            g.dispose();
            bi.flush();
            classLoader.close();
            return bi;
        } catch (Exception e) {
            e.printStackTrace();
        }
        return null;
    }  
	

}
