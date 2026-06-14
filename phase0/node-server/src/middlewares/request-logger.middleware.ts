import morgan from "morgan";

morgan.token("requestId", (req: any) => req.requestId || "-");

export const requestLogger = morgan(
  ":method :url :status :response-time ms requestId=:requestId ip=:remote-addr",
);
