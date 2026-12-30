/* Bundles the scripts and the stylesheets of the site into ../../assets. Run by build.py when node_modules is installed. */
import { build } from "esbuild";
const out = process.env.AP_OUT || "../../assets";
const js = { bundle: true, minify: true, format: "iife", target: ["es2019"], legalComments: "none", logLevel: "info", loader: { ".json": "json", ".glsl": "text" } };
const glsl = { name: "glsl", setup(b) { b.onLoad({ filter: /\.glsl$/ }, async (a) => {
  const fs = await import("fs"); let s = fs.readFileSync(a.path, "utf8");
  s = s.replace(/\/\/.*$/gm, "").replace(/\/\*[\s\S]*?\*\//g, "").split("\n").map((l) => l.trim()).filter(Boolean).join("\n");
  return { contents: s, loader: "text" }; }); } };
await build({ ...js, plugins: [glsl], entryPoints: { motion: "motion.src.js", home: "home.src.js", globe: "globe.src.js" }, outdir: out + "/js" });
await build({ bundle: true, minify: true, logLevel: "info", target: ["safari15.4", "chrome100", "firefox100"], external: ["../fonts/*", "../img/*"], entryPoints: { core: "../css/core.css", pages: "../css/pages.css", reading: "../css/reading.css", tools: "../css/tools.css" }, outdir: out + "/css" });
