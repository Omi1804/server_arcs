import express from "express";
import { prisma } from "../config/prisma.js";
import { AppError } from "../errors/AppError.js";
const router = express.Router();

router.get("/health", async (req, res) => {
  try {
    await prisma.$queryRaw`SELECT 1`;
    res.status(200).json({ message: "Server is healthy" });
  } catch (error: Error | unknown) {
    console.error(
      "Health check failed:",
      error instanceof Error ? error.message : error,
    );
    throw new AppError(
      "Database connection failed",
      503,
      "SERVICE_UNAVAILABLE",
      true,
    );
  }
});

export default router;
