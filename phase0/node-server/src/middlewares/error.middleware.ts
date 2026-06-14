import type { Response, Request, NextFunction } from "express";
import { AppError } from "../errors/AppError.js";

export const errorMiddleware = (
  error: Error | AppError,
  req: Request,
  res: Response,
  next: NextFunction,
) => {
  if (error instanceof AppError) {
    return res.status(error.statusCode).json({
      success: false,
      message: error.message,
      code: error.code,
      statusCode: error.statusCode,
    });
  }

  return res.status(500).json({
    success: false,
    message: "Internal Server Error",
    code: "INTERNAL_SERVER_ERROR",
    statusCode: 500,
  });
};
