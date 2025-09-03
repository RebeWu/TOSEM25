package org.example;

import com.google.common.cache.Cache;
import com.google.common.cache.CacheBuilder;
import com.google.common.util.concurrent.RateLimiter;

public class Main {
    public static void main(String[] args) {
        // 1. Guava Cache 示例
        Cache<String, String> cache = CacheBuilder.newBuilder().build();
        cache.put("key1", "value1");
        String value = cache.getIfPresent("key1");
        System.out.println("Cache Example: " + value);

        // 2. Guava RateLimiter 示例
        RateLimiter rateLimiter = RateLimiter.create(2.0); // 每秒最多处理两个请求
        for (int i = 0; i < 5; i++) {
            double waitTime = rateLimiter.acquire();
            System.out.println("RateLimiter Example: Acquired token, waiting time: " + waitTime);
        }

        // 3. Guava字符串处理示例
        String originalString = "   Guava String Example   ";
        String trimmedString = com.google.common.base.Strings.emptyToNull(originalString.trim());
        System.out.println("Trimmed String: " + trimmedString);
    }
}
