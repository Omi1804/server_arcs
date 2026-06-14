import type { Request, Response, NextFunction } from "express";
import { AppError } from "../errors/AppError.js";

export const notFoundMiddleware = (
  req: Request,
  res: Response,
  next: NextFunction,
) => {
  const route = req.originalUrl;

  next(new AppError(`Route ${route} not found`, 404, "ROUTE_NOT_FOUND"));
};
