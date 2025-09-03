package org.example;

import org.apache.commons.imaging.Imaging;
import org.apache.commons.imaging.ImagingException;

import java.io.File;
import java.io.IOException;
import java.awt.image.BufferedImage;

public class Main {
    public static void main(String[] args) {
        try {
            File imageFile = new File("test.jpg");
            BufferedImage image = Imaging.getBufferedImage(imageFile);

            // 输出基本信息
            System.out.println("图像格式: " + Imaging.guessFormat(imageFile));
            System.out.println("宽度: " + image.getWidth());
            System.out.println("高度: " + image.getHeight());
        } catch (ImagingException | IOException e) {
            e.printStackTrace();
        }
    }
}