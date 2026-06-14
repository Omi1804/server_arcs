import type { Request, Response, NextFunction } from "express";
import { v4 as uuidv4 } from "uuid";

declare global {
  namespace Express {
    interface Request {
      requestId?: string;
    }
  }
}

export const requestIdMiddleware = (
  req: Request,
  res: Response,
  next: NextFunction,
) => {
  const requestId = uuidv4();
  /**
   * Now every request gets a unique ID.
   * This is extremely useful when frontend says:
   * API failed
   * You can ask for request ID and trace it in logs.
   */
  req.requestId = requestId;
  res.setHeader("X-Request-Id", requestId);

  next();
};
