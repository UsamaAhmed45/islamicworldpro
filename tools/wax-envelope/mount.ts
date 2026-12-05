import { createEngine, resolveFace, LOOKS, DEFAULT_HEADING_FONT, DEFAULT_NAMES_FONT, DEFAULT_SEAL_FONT, DEFAULT_TEXT_FONT, DEFAULT_ADVANCED } from "./WaxEnvelope"

// Islamic World Pro: an emerald envelope sealed with gold wax, crescent pressed into the seal.
function mount(root: HTMLDivElement) {
  const canvas = document.createElement("canvas")
  Object.assign(canvas.style, { position: "absolute", inset: "0", width: "100%", height: "100%", display: "block", opacity: "0", transition: "opacity .35s ease", pointerEvents: "none" })
  root.appendChild(canvas)
  const e = LOOKS.emerald
  const pal = { envelope: "#0f4a35", envelopeShade: "#082a1e", linerBg: "#0b3324", linerInk: "#d4af37", paper: "#fbf6e8", ink: "#0b3d2a", accent: "#b8913e", script: "#0b3d2a", muted: "#8b9690", outsideInk: "#0f4a35", seal: "#c9a44c" }
  const d = root.dataset
  const letter = {
    heading: d.heading || "السَّلَامُ عَلَيْكُمْ",
    subheading: d.subheading || "A GIFT FOR EVERY MUSLIM",
    names: d.names || "Islamic World Pro",
    date: d.date || "Free · No ads · No subscription",
    time: d.time || "Qur'an · Prayer · Hifz · Hadith · Azkar",
    venue: d.venue || "GET IT ON GOOGLE PLAY",
    address: d.address || "islamicworldpro.com",
    note: d.note || "Share it — Sadaqah Jariyah",
    reply: d.reply || "Made with care for the Ummah",
    outside: d.outside || "For you",
    seal: "",
  }
  const engine = createEngine(root, canvas, {
    pal, pattern: "dots", ornament: "crescent", border: true, seal: true, sealSize: 105, letter,
    heading: resolveFace({ fontFamily: "Amiri", fontWeight: 700, fontStyle: "normal", fontSize: 50, lineHeight: 1.2 }, DEFAULT_HEADING_FONT, "Georgia, serif"),
    names: resolveFace({ fontFamily: "Cormorant Garamond", fontWeight: 700, fontStyle: "italic", fontSize: 50 }, DEFAULT_NAMES_FONT, "Georgia, serif"),
    text: resolveFace({ fontFamily: "Inter", fontWeight: 600, fontSize: 17 }, DEFAULT_TEXT_FONT, '"Helvetica Neue", Arial, sans-serif'),
    sealFace: resolveFace({}, DEFAULT_SEAL_FONT, "Georgia, serif"),
    scale: 122, place: { x: 0, y: 0, angle: 0, tilt: 0 },
    opening: { openOn: "tap", delay: 1.2, loop: false, hold: 4, nudge: true },
    pointer: { follow: 5, peek: true, drag: true, float: 3 },
    speed: 5, adv: { ...DEFAULT_ADVANCED, shadow: 0.32, lightHeight: 58 },
  } as any)
  void e
  return engine
}
document.querySelectorAll<HTMLDivElement>("[data-wax-envelope]").forEach(mount)
