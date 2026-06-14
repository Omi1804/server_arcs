import "dotenv/config";
import express from "express";
const app = express();
const PORT = process.env.PORT || 3000;
import cors from "cors";
import healthRoutes from "./routes/health.js";
import swaggerUi from "swagger-ui-express";
import { swaggerSpec } from "./config/swagger.js";
import { initRedis } from "./config/redis.js";
import { notFoundMiddleware } from "./middlewares/notfound.middleware.js";
import { errorMiddleware } from "./middlewares/error.middleware.js";
import { requestIdMiddleware } from "./middlewares/request-id.middleware.js";
import { requestLogger } from "./middlewares/request-logger.middleware.js";

app.use(cors());
app.use(express.json());

app.use(requestIdMiddleware);
app.use(requestLogger);

app.use("/api/docs", swaggerUi.serve, swaggerUi.setup(swaggerSpec));

app.use("/api/v1", healthRoutes);

// global error middlewares --> to get consistent error responses across the apps (order matters a lot)
app.use(notFoundMiddleware);
app.use(errorMiddleware);

async function startServer() {
  try {
    // await initRedis();

    app.listen(PORT, () => {
      console.log(`Server is running on port ${PORT}`);
    });
  } catch (error) {
    console.error("Error starting server:", error);
  }
}

startServer();
