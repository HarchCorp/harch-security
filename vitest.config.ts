import { defineConfig } from "vitest/config"
import path from "node:path"

// Tests run against a dedicated SQLite database (db/test.db) so the
// development database is never touched. Run `bun run test` which pushes the
// schema to the test database first (see package.json).
process.env.DATABASE_URL ??= "file:/home/z/my-project/db/test.db"

export default defineConfig({
  resolve: {
    alias: {
      "@": path.resolve(__dirname, "src"),
    },
  },
  test: {
    environment: "node",
    include: ["tests/**/*.test.ts"],
    testTimeout: 30000,
    hookTimeout: 30000,
  },
})
