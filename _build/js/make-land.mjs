// The land of the world as one bit per cell (0.5 degrees), for the globe on the home: assets/img/land.png is read by globe.js, which then
// places its own fine dots wherever there is land. Run by hand (npm i world-atlas topojson-client d3-geo), the result is committed.
import fs from "node:fs";
import zlib from "node:zlib";
import { geoContains } from "d3-geo";
import { feature } from "topojson-client";
const topo = JSON.parse(fs.readFileSync(new URL("./node_modules/world-atlas/land-50m.json", import.meta.url)));
const land = feature(topo, topo.objects.land).features[0].geometry;
const polys = (land.type === "MultiPolygon" ? land.coordinates : [land.coordinates]).map((c) => {
  let a = 180, b = 90, d = -180, e = -90; for (const [x, y] of c[0]) { a = Math.min(a, x); d = Math.max(d, x); b = Math.min(b, y); e = Math.max(e, y); }
  return { g: { type: "Polygon", coordinates: c }, a, b, d, e };
});
const W = 720, H = 360, STEP = 360 / W, raw = Buffer.alloc((W / 8 + 1) * H); let n = 0;
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  const lon = -180 + (x + 0.5) * STEP, lat = 90 - (y + 0.5) * STEP; if (lat < -57) continue; // no Antarctica: a cleaner silhouette
  if (polys.some((p) => lon >= p.a - 0.01 && lon <= p.d + 0.01 && lat >= p.b - 0.01 && lat <= p.e + 0.01 && geoContains(p.g, [lon, lat]))) { raw[y * (W / 8 + 1) + 1 + (x >> 3)] |= 128 >> (x & 7); n++; }
}
const crcT = Array.from({ length: 256 }, (_, i) => { let c = i; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; return c >>> 0; });
const crc = (b) => { let c = ~0; for (const v of b) c = crcT[(c ^ v) & 255] ^ (c >>> 8); return (~c) >>> 0; };
const chunk = (t, d) => { const h = Buffer.alloc(4); h.writeUInt32BE(d.length); const b = Buffer.concat([Buffer.from(t), d]), e = Buffer.alloc(4); e.writeUInt32BE(crc(b)); return Buffer.concat([h, b, e]); };
const ihdr = Buffer.alloc(13); ihdr.writeUInt32BE(W, 0); ihdr.writeUInt32BE(H, 4); ihdr[8] = 1; // one bit, greyscale
const png = Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk("IHDR", ihdr), chunk("IDAT", zlib.deflateSync(raw, { level: 9 })), chunk("IEND", Buffer.alloc(0))]);
fs.writeFileSync(new URL("../../assets/img/land.png", import.meta.url), png); console.log("land cells", n, "of", W * H, "bytes", png.length);
