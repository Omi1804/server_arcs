import swaggerJsdoc from "swagger-jsdoc";

export const swaggerSpec = swaggerJsdoc({
  definition: {
    openapi: "3.0.0",
    info: {
      title: "SaaS Backend API",
      version: "1.0.0",
      description: "API documentation for Phase 0 SaaS backend",
    },
    servers: [
      {
        url: "http://localhost:8000/api/v1",
        description: "Local development server",
      },
    ],
  },
  apis: ["./src/routes/*.ts"],
});
