import { spawn } from "node:child_process";
import { Plugin } from "@opencode/plugin";

export default Plugin.define({
  id: "sloperator.run-slop",
  setup: async (ctx) => {
    await ctx.tool.transform((tools) => {
      tools.add({
        name: "run_slop",
        description: "Run a SlopLang file with sloperator from the project root",
        input: {
          type: "object",
          properties: {
            path: { type: "string", description: "Path to the SlopLang file" },
          },
          required: ["path"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input, context) => {
          const { path } = input as { path: string };
          const result = await new Promise<{
            stdout: string;
            stderr: string;
            exitCode: number | null;
          }>((resolve, reject) => {
            const child = spawn("uv", ["run", "--no-active", "sloperator.py", path], {
              cwd: ctx.location.project.directory,
              signal: context.signal,
            });
            let stdout = "";
            let stderr = "";
            child.stdout.setEncoding("utf8");
            child.stderr.setEncoding("utf8");
            child.stdout.on("data", (data: string) => { stdout += data; });
            child.stderr.on("data", (data: string) => { stderr += data; });
            child.on("error", reject);
            child.on("close", (exitCode) => resolve({ stdout, stderr, exitCode }));
          });
          return { content: JSON.stringify(result) };
        },
      });
    });
  },
});
