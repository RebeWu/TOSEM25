package org.example;
import java.net.URL;
import java.net.URLClassLoader;
import java.lang.reflect.Method;
import java.util.HashMap;
import java.net.URL;
import java.net.URLClassLoader;
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello world!");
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

    try {
        URL[] urls = new URL[]{
                new URL("file:"+"lib/httpclient-4.5.13.jar"),
                new URL("file:"+"lib/httpcore-4.4.13.jar"),
                new URL("file:"+"lib/commons-logging-1.2.jar"),
                new URL("file:"+"lib/commons-codec-1.11.jar")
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
}