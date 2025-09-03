package org.example;



import java.lang.reflect.Constructor;
import java.net.URL;
import java.net.URLClassLoader;
import java.net.URL;
import java.net.URLClassLoader;
import java.lang.reflect.Method;

public class DynamicJarLoader {
public static void test_dynamicJarLoader() {
    try {
        // JAR 文件路径，包括 JUnit Jupiter Engine 及其依赖
        URL[] urls = new URL[]{
                new URL("file:"+"lib/hibernate-core-6.4.10.Final.jar"),
                new URL("file:"+"lib/jakarta.persistence-api-3.1.0.jar"),
                new URL("file:"+"lib/jakarta.transaction-api-2.0.1.jar"),
                new URL("file:"+"lib/jboss-logging-3.5.3.Final.jar"),
                new URL("file:"+"lib/hibernate-commons-annotations-6.0.6.Final.jar"),

                new URL("file:/"+"lib/classmate-1.7.0.jar"),

                new URL("file:/"+"lib/jakarta.xml.bind-api-4.0.2.jar")

        };
        try (URLClassLoader classLoader = new URLClassLoader(urls)) {
            Class<?> sessionFactoryClass = classLoader.loadClass("org.hibernate.SessionFactory");
//            Class<?> configurationClass = classLoader.loadClass("org.hibernate.cfg.Configuration");
//            Object configuration = configurationClass.getDeclaredConstructor().newInstance();
//            Method buildSessionFactory = configurationClass.getMethod("buildSessionFactory");
//            Object sessionFactory = buildSessionFactory.invoke(configuration);
            System.out.println("SessionFactory created: " + sessionFactoryClass);
        }
    } catch (Exception e) {
        e.printStackTrace();
    }
}
    public static void main(String[] args) throws Exception {
        // Path to your ASM JAR file
        String jarPath = "lib/asm-9.6.jar";
        test_dynamicJarLoader();
        // Create a URLClassLoader with the JAR file
        URLClassLoader classLoader = new URLClassLoader(new URL[]{new URL("file:" + jarPath)});

        // Load a class from the JAR file
        String asmClassName = "org.objectweb.asm.ClassWriter"; // Replace with the actual class name
        Class<?> asmClass = classLoader.loadClass(asmClassName);

        // Get the constructor with the appropriate parameters
        Constructor<?> constructor = asmClass.getDeclaredConstructor(int.class);

        int ASM9 = 9 << 16 | 0 << 8;
        Object asmInstance = constructor.newInstance(ASM9); // Replace with the appropriate parameter
        // Perform any operations you need with the loaded class
        System.out.println("Loaded ASM Class: " + asmInstance.getClass().getName());

    }
}