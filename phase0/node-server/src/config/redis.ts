import { Redis } from "ioredis";

export const redis = new Redis({
  host: process.env.REDIS_HOST || "localhost",
  port: Number(process.env.REDIS_PORT) || 6379,
  password: process.env.REDIS_PASSWORD || undefined,
  maxRetriesPerRequest: 3,
  lazyConnect: true,
});

export const initRedis = async () => {
  if (redis.status === "wait") {
    await redis.connect();
  }
  await redis.ping();
  console.log("Redis connection initialized and ping successful");
};

redis.on("error", (err) => {
  console.error("Redis connection error:", err);
});
