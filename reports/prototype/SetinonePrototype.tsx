import * as React from "react"
import { useEffect, useLayoutEffect, useRef, useState } from "react"

// Images exported from the Figma designs (Setinone.ae – Website)
const IMG: Record<string, string> = {
    dHome: "https://framerusercontent.com/images/HZQEvKXnw0ICDrZQr6MxEvSZKQ.jpg",
    dSoto: "https://framerusercontent.com/images/sBNMB4xjfGhZo6M1u0Usnr5PKg8.jpg",
    dMoors: "https://framerusercontent.com/images/mbUz2CBHykg9Q7ihx3bBmtpDzE.jpg",
    dCheckout: "https://framerusercontent.com/images/1XjfDDWVRYUHAw07oSWLFBJjSdU.jpg",
    dOrder: "https://framerusercontent.com/images/hjRXPr9Lsp2kHTEQg9jgbFpZLYs.jpg",
    dHeader: "https://framerusercontent.com/images/DSkY2nxZWOQtTVKKA6x6NXdkU.jpg",
    dFooter: "https://framerusercontent.com/images/6HAAACzSGD8WkR37vFxMW576Fk.jpg",
    mHome: "https://framerusercontent.com/images/JGChRX8uDKKtUV4j795g9Xb4.jpg",
    mSoto: "https://framerusercontent.com/images/jZLWwRNudqBIBBHciieLSuha80E.jpg",
    mMoors: "https://framerusercontent.com/images/ZdCb9W5B5fiR74sPj56ILlfrOI.jpg",
    mCheckout: "https://framerusercontent.com/images/p22aBpleed8abFyjzaHIZhsBsxY.jpg",
    mOrder: "https://framerusercontent.com/images/Nn2RPOj4A3LJgIKTNdOeTVhw.jpg",
    mHeader: "https://framerusercontent.com/images/fGTrCqtilcyRh4rIcvio7Eff7M.jpg",
    mFooter: "https://framerusercontent.com/images/YaYYVDEV5ZX8vO7TKJfZdKy3dU.jpg",
    sprite: "https://framerusercontent.com/images/Lt2RzSn58eDSz9EcoNZ9BEIY.jpg",
}
const SPRITE_COLS = 6
const SPRITE_ROWS = 4

type Product = { id: string; name: string; brand: string; price: number; old: number; i: number; fast: boolean }
const RAW: Array<[string, string, string, number, number, boolean]> = [
    ["wreath", "Red Berry Wreath", "Homelves", 349, 499, true],
    ["garland", "Berry & Pine Table Garland", "Studio Obliq", 289, 415, false],
    ["nutcracker", "Nutcracker Soldier Figure", "Conceptual", 459, 659, true],
    ["birch", "Warm-White LED Birch Tree", "Conceptual", 619, 885, true],
    ["peppermint", "Peppermint Candy Ornament", "Homelves", 79, 115, false],
    ["arco", "Arco Sideboard - Green", "Homelves", 4199, 5327, true],
    ["dolly", "Dolly Coffee Table Cream", "Studio Obliq", 1859, 3099, true],
    ["molaro", "Molaro Lounge Chair", "Conceptual", 10400, 0, false],
    ["ardelle", "Ardelle Dining Table", "Conceptual", 9060, 15100, true],
    ["marion", "Marion Bed With Headboard", "Enza Home", 4230, 6030, false],
    ["harbor", "Harbor 3-Seater Sofa", "Seating", 8950, 0, true],
    ["aster", "Aster Lounge Chair", "Seating", 3480, 0, false],
    ["cove", "Cove Coffee Table", "Tables", 2650, 0, true],
    ["forma", "Forma Sideboard", "Storage", 5950, 0, false],
    ["milo", "Milo Round Ottoman", "Seating", 1290, 0, true],
    ["marin", "Marin Teak Sofa", "Outdoor seating", 3600, 4500, false],
    ["sora", "Sora Stone Coffee Table", "Outdoor tables", 1280, 1600, true],
    ["briar", "Briar Rope Lounge Chair", "Outdoor seating", 1400, 2000, true],
    ["alder", "Alder Teak Dining Table", "Outdoor dining", 4160, 5200, false],
    ["vale", "Vale Mesh Sun Lounger", "Poolside furniture", 1960, 2800, true],
    ["soto", "Soto Sofa · 4 Seater, Oyster", "Collide", 8490, 0, true],
    ["moors", "Moors Modular Sofa · One piece, Tan leather", "Conceptual", 7150, 0, true],
]
const PRODUCTS: Record<string, Product> = {}
RAW.forEach((r, i) => { PRODUCTS[r[0]] = { id: r[0], name: r[1], brand: r[2], price: r[3], old: r[4], i, fast: r[5] } })

// Options shown in the floating add to cart on the two product pages
type Opt = { id: string; label: string; price: number; soldOut?: boolean }
const OPTIONS: Record<string, { label: string; list: Opt[] }> = {
    soto: { label: "Size and colour", list: [
        { id: "soto", label: "4 Seater · Oyster", price: 8490 },
        { id: "soto-4-oat", label: "4 Seater · Oat", price: 8490 },
        { id: "soto-4-steel", label: "4 Seater · Steel", price: 8490 },
        { id: "soto-3", label: "3 Seater · Oyster", price: 5900 },
        { id: "soto-2", label: "2 Seater · Oyster", price: 0, soldOut: true },
    ] },
    moors: { label: "Pieces", list: [
        { id: "moors", label: "One piece · Tan leather", price: 7150 },
        { id: "moors-pair", label: "A pair, 210 cm · Tan leather", price: 14300 },
    ] },
}
for (const base of Object.keys(OPTIONS)) for (const o of OPTIONS[base].list) if (!o.soldOut && !(o.id in PRODUCTS)) { const b = PRODUCTS[base]; PRODUCTS[o.id] = { ...b, id: o.id, name: b.name.split(" · ")[0] + " · " + o.label, price: o.price } }

type Box = [number, number, number, number]
// Product page images: size, the main Add to cart box and the footer height (design pixels)
const PDP_GEOM: Record<string, Record<"d" | "m", { w: number; h: number; add: Box; foot: number }>> = {
    soto: { d: { w: 1440, h: 7743, add: [911, 699, 450, 54], foot: 1265 }, m: { w: 390, h: 9382, add: [178, 1217, 196, 54], foot: 1516 } },
    moors: { d: { w: 1440, h: 7955, add: [911, 458, 450, 54], foot: 1265 }, m: { w: 390, h: 9507, add: [178, 949, 196, 54], foot: 1516 } },
}
type CardSpot = { pid: string; box: Box; add: Box }
// Desktop home (1440 wide): visible product cards and their Add to cart buttons
const D_CARDS: CardSpot[] = [
    { pid: "wreath", box: [80, 2080, 275, 442], add: [98, 2460, 239, 34] },
    { pid: "garland", box: [375, 2080, 275, 442], add: [393, 2460, 239, 34] },
    { pid: "nutcracker", box: [670, 2080, 275, 442], add: [688, 2460, 239, 34] },
    { pid: "birch", box: [965, 2080, 275, 462], add: [983, 2480, 239, 34] },
    { pid: "peppermint", box: [1260, 2080, 180, 442], add: [1278, 2460, 162, 34] },
    { pid: "arco", box: [80, 3313, 275, 462], add: [98, 3713, 239, 34] },
    { pid: "dolly", box: [375, 3313, 275, 442], add: [393, 3693, 239, 34] },
    { pid: "molaro", box: [670, 3313, 275, 442], add: [688, 3693, 239, 34] },
    { pid: "ardelle", box: [965, 3313, 275, 442], add: [983, 3693, 239, 34] },
    { pid: "marion", box: [1260, 3313, 100, 442], add: [1278, 3693, 82, 34] },
    { pid: "harbor", box: [80, 5688, 240, 403], add: [88, 6046, 225, 34] },
    { pid: "aster", box: [340, 5688, 240, 403], add: [347, 6046, 225, 34] },
    { pid: "cove", box: [600, 5688, 240, 403], add: [607, 6046, 225, 34] },
    { pid: "forma", box: [859, 5688, 240, 403], add: [867, 6046, 225, 34] },
    { pid: "milo", box: [1119, 5688, 240, 403], add: [1127, 6046, 225, 34] },
    { pid: "marin", box: [80, 9030, 275, 442], add: [98, 9410, 239, 34] },
    { pid: "sora", box: [375, 9030, 275, 442], add: [393, 9410, 239, 34] },
    { pid: "briar", box: [670, 9030, 275, 442], add: [688, 9410, 239, 34] },
    { pid: "alder", box: [965, 9030, 275, 442], add: [983, 9410, 239, 34] },
    { pid: "vale", box: [1260, 9030, 180, 442], add: [1278, 9410, 162, 34] },
]
// Mobile home (390 wide): product rows rendered live so they scroll sideways
const M_ROWS: Array<{ y: number; h: number; pids: string[]; mix: number[] }> = [
    { y: 2377, h: 431, pids: ["wreath", "garland", "nutcracker", "birch", "peppermint"], mix: [1, 0, 1, 1, 0] },
    { y: 3328, h: 431, pids: ["arco", "dolly", "molaro", "ardelle", "marion"], mix: [1, 1, 0, 1, 0] },
    { y: 4907, h: 403, pids: ["harbor", "aster", "cove", "forma", "milo"], mix: [1, 0, 1, 0, 1] },
    { y: 8116, h: 431, pids: ["marin", "sora", "briar", "alder", "vale"], mix: [0, 1, 1, 0, 1] },
]

type Page = "home" | "soto" | "moors" | "cart" | "checkout" | "order"
type Line = { pid: string; qty: number }

const C = { ink: "#13322b", body: "#4f5a55", muted: "#6b6f6c", rust: "#b54b26", line: "#dfe4e2", soft: "#f9f9f9", mint: "#eef2ef", ok: "#1f7a4d", white: "#ffffff" }
const FONT = "Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
const fmt = (n: number) => n.toLocaleString("en-US", { maximumFractionDigits: 2 })
// Card click goes to one of the two designed product pages, mixed per product
const pageFor = (pid: string): Page => { let h = 0; for (let k = 0; k < pid.length; k++) h = (h * 31 + pid.charCodeAt(k)) % 997; return h % 2 === 0 ? "soto" : "moors" }

function Dirham({ size = 12, color = "currentColor" }: { size?: number; color?: string }) {
    return (
        <svg width={size * 1.15} height={size} viewBox="0 0 14 12" style={{ display: "inline-block", verticalAlign: "-1px", marginRight: 3 }} aria-label="AED">
            <path d="M3 1h3.6a5 5 0 0 1 0 10H3z" fill="none" stroke={color} strokeWidth="1.6" />
            <path d="M0.5 4.6h11M0.5 7.4h11" stroke={color} strokeWidth="1.1" />
        </svg>
    )
}
function Price({ value, size = 15, color = C.ink, weight = 600 }: { value: number; size?: number; color?: string; weight?: number }) {
    return <span style={{ color, fontWeight: weight, fontSize: size, whiteSpace: "nowrap" }}><Dirham size={size * 0.78} color={color} />{fmt(value)}</span>
}
const Icon = {
    truck: (c = C.ink, s = 14) => <svg width={s} height={s} viewBox="0 0 24 24" fill="none" stroke={c} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d="M3 6h11v10H3zM14 10h4l3 3v3h-7" /><circle cx="7" cy="17" r="2" /><circle cx="17" cy="17" r="2" /></svg>,
    trash: (c = C.ink, s = 16) => <svg width={s} height={s} viewBox="0 0 24 24" fill="none" stroke={c} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13" /></svg>,
    close: (c = C.ink, s = 20) => <svg width={s} height={s} viewBox="0 0 24 24" fill="none" stroke={c} strokeWidth="1.8" strokeLinecap="round"><path d="M6 6l12 12M18 6L6 18" /></svg>,
    check: (c = C.ok, s = 16) => <svg width={s} height={s} viewBox="0 0 24 24" fill="none" stroke={c} strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M5 12.5l4.5 4.5L19 7" /></svg>,
    left: (c = C.ink, s = 16) => <svg width={s} height={s} viewBox="0 0 24 24" fill="none" stroke={c} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d="M15 5l-7 7 7 7" /></svg>,
    bag: (c = C.ink, s = 40) => <svg width={s} height={s} viewBox="0 0 24 24" fill="none" stroke={c} strokeWidth="1.4" strokeLinecap="round" strokeLinejoin="round"><path d="M5 8h14l-1 12H6z" /><path d="M9 8V6a3 3 0 0 1 6 0v2" /></svg>,
}

function Thumb({ pid, size }: { pid: string; size: number }) {
    const p = PRODUCTS[pid]
    const col = p.i % SPRITE_COLS, row = Math.floor(p.i / SPRITE_COLS)
    return <div role="img" aria-label={p.name} style={{ width: size, height: size, flex: "none", borderRadius: 6, backgroundColor: C.soft, backgroundImage: "url(" + IMG.sprite + ")", backgroundSize: SPRITE_COLS * 100 + "% " + SPRITE_ROWS * 100 + "%", backgroundPosition: (col / (SPRITE_COLS - 1)) * 100 + "% " + (row / (SPRITE_ROWS - 1)) * 100 + "%" }} />
}

function Stepper({ qty, onInc, onDec, dark = false, height = 34, width }: { qty: number; onInc: () => void; onDec: () => void; dark?: boolean; height?: number; width?: number | string }) {
    const fg = dark ? C.white : C.ink
    const btn: React.CSSProperties = { width: height, height, border: 0, background: "transparent", color: fg, cursor: "pointer", display: "flex", alignItems: "center", justifyContent: "center", fontSize: 18, padding: 0 }
    return (
        <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", height, width: width ?? "auto", borderRadius: height / 2, background: dark ? C.ink : C.white, border: dark ? "none" : "1px solid " + C.ink, boxSizing: "border-box", fontFamily: FONT }}>
            <button style={btn} aria-label={qty === 1 ? "Remove" : "Decrease"} onClick={(e) => { e.stopPropagation(); onDec() }}>{qty === 1 ? Icon.trash(fg, 15) : "−"}</button>
            <span style={{ minWidth: 24, textAlign: "center", fontWeight: 600, fontSize: 14, color: fg }}>{qty}</span>
            <button style={btn} aria-label="Increase" onClick={(e) => { e.stopPropagation(); onInc() }}>+</button>
        </div>
    )
}

function Hot({ b, label, onClick, style }: { b: Box; label: string; onClick: () => void; style?: React.CSSProperties }) {
    return <button aria-label={label} title={label} onClick={onClick} style={{ position: "absolute", left: b[0], top: b[1], width: b[2], height: b[3], background: "transparent", border: 0, padding: 0, cursor: "pointer", ...style }} />
}
function Badge({ x, y, n, size = 18 }: { x: number; y: number; n: number; size?: number }) {
    if (n <= 0) return null
    return <div style={{ position: "absolute", left: x, top: y, minWidth: size, height: size, padding: "0 " + Math.round(size / 4) + "px", boxSizing: "border-box", borderRadius: size / 2, background: C.rust, color: C.white, fontSize: Math.round(size * 0.62), fontWeight: 700, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: FONT, pointerEvents: "none", boxShadow: "0 0 0 2px #fff" }}>{n}</div>
}

// A designed page image at full width, with an unscaled base-size layer for hotspots
function ImagePage({ img, w, h, vw, children }: { img: string; w: number; h: number; vw: number; children?: React.ReactNode }) {
    const s = vw / w
    return (
        <div style={{ position: "relative", width: "100%", height: h * s, overflow: "hidden" }}>
            <img src={img} alt="" draggable={false} style={{ position: "absolute", left: 0, top: 0, width: "100%", height: h * s, display: "block", userSelect: "none" }} />
            <div style={{ position: "absolute", left: 0, top: 0, width: w, height: h, transform: "scale(" + s + ")", transformOrigin: "0 0" }}>{children}</div>
        </div>
    )
}

function MobileCard({ pid, fast, qty, onOpen, onAdd, onInc, onDec }: { pid: string; fast: boolean; qty: number; onOpen: () => void; onAdd: () => void; onInc: () => void; onDec: () => void }) {
    const p = PRODUCTS[pid]
    const off = p.old ? Math.round((1 - p.price / p.old) * 100) : 0
    return (
        <div onClick={onOpen} style={{ width: 240, flex: "none", background: C.white, borderRadius: 10, padding: 8, boxSizing: "border-box", cursor: "pointer", display: "flex", flexDirection: "column", gap: 6, fontFamily: FONT, boxShadow: "0 1px 3px rgba(0,0,0,.06)" }}>
            <div style={{ position: "relative" }}>
                <Thumb pid={pid} size={224} />
                {off > 0 && <div style={{ position: "absolute", left: 8, top: 8, background: C.rust, color: C.white, fontSize: 11, fontWeight: 700, padding: "3px 7px", borderRadius: 4 }}>-{off}%</div>}
            </div>
            <div style={{ fontSize: 12, color: C.muted, marginTop: 4 }}>{p.brand}</div>
            <div style={{ display: "flex", gap: 8, alignItems: "flex-start" }}>
                <div style={{ flex: 1, fontSize: 15, color: C.ink, lineHeight: "20px", height: 40, overflow: "hidden" }}>{p.name}</div>
                {fast && <div style={{ display: "flex", alignItems: "center", gap: 4, fontSize: 12, fontWeight: 600, color: C.ink, paddingTop: 2 }}>{Icon.truck(C.ink, 14)}48hrs</div>}
            </div>
            <div style={{ display: "flex", alignItems: "baseline", gap: 6 }}><Price value={p.price} size={17} color={C.rust} weight={700} />{p.old > 0 && <span style={{ fontSize: 12, color: C.muted, textDecoration: "line-through" }}>{fmt(p.old)}</span>}</div>
            <div style={{ flex: 1 }} />
            <div onClick={(e) => e.stopPropagation()}>
                {qty > 0 ? <Stepper qty={qty} onInc={onInc} onDec={onDec} dark width="100%" /> : <button onClick={onAdd} style={{ width: "100%", height: 34, borderRadius: 17, border: 0, background: C.ink, color: C.white, fontWeight: 600, fontSize: 12, letterSpacing: ".04em", cursor: "pointer", fontFamily: FONT }}>ADD TO CART</button>}
            </div>
        </div>
    )
}

function Header({ mobile, vw, count, go, openBag }: { mobile: boolean; vw: number; count: number; go: (p: Page) => void; openBag: () => void }) {
    return mobile ? (
        <ImagePage img={IMG.mHeader} w={390} h={155} vw={vw}>
            <Hot b={[100, 40, 190, 50]} label="Home" onClick={() => go("home")} />
            <Hot b={[334, 38, 52, 52]} label="Bag" onClick={openBag} />
            <Badge x={364} y={44} n={count} />
        </ImagePage>
    ) : (
        <ImagePage img={IMG.dHeader} w={1440} h={171} vw={vw}>
            <Hot b={[640, 48, 200, 56]} label="Home" onClick={() => go("home")} />
            <Hot b={[1300, 48, 110, 56]} label="Bag" onClick={openBag} />
            <Badge x={1315} y={58} n={count} size={15} />
        </ImagePage>
    )
}

function Summary({ count, subtotal, mobile, onContinue }: { count: number; subtotal: number; mobile: boolean; onContinue: () => void }) {
    const row: React.CSSProperties = { display: "flex", justifyContent: "space-between", alignItems: "center", fontSize: 14, color: C.body }
    return (
        <div style={{ border: "1px solid " + C.line, borderRadius: 10, padding: mobile ? 16 : 24, display: "flex", flexDirection: "column", gap: 14, background: C.white }}>
            <div style={{ fontSize: 20, fontWeight: 600, color: C.ink }}>Order summary</div>
            <div style={row}><span>Subtotal ({count} {count === 1 ? "piece" : "pieces"})</span><Price value={subtotal} size={14} /></div>
            <div style={row}><span>Delivery and assembly</span><span style={{ color: C.ink, fontWeight: 600 }}>Free</span></div>
            <div style={{ height: 1, background: C.line }} />
            <div style={{ ...row, color: C.ink }}><span style={{ fontSize: 17, fontWeight: 600 }}>Total <span style={{ fontSize: 12, color: C.muted, fontWeight: 400 }}>VAT included</span></span><Price value={subtotal} size={20} weight={700} /></div>
            <div style={{ display: "flex", alignItems: "center", gap: 6, flexWrap: "wrap", fontSize: 13, color: C.body }}>
                <span style={{ background: "#3bffc1", color: "#0b0b0b", fontWeight: 700, borderRadius: 4, padding: "2px 6px" }}>tabby</span>
                <span style={{ background: "linear-gradient(90deg,#fcd2c1,#d8c2f5)", color: "#0b0b0b", fontWeight: 700, borderRadius: 4, padding: "2px 6px" }}>tamara</span>
                <span>or 4 interest-free payments of</span><Price value={Math.round(subtotal / 4 * 100) / 100} size={13} />
            </div>
            <button onClick={onContinue} style={{ height: 52, borderRadius: 26, border: 0, background: C.ink, color: C.white, fontSize: 15, fontWeight: 600, cursor: "pointer", fontFamily: FONT }}>Continue to Delivery Details  ›</button>
            <div style={{ fontSize: 12, color: C.muted, textAlign: "center" }}>Secure checkout · Easy returns · Delivery in 48 hours</div>
        </div>
    )
}

function FloatingBar({ base, mobile, visible, pid, qty, onPick, onAdd, onInc, onDec }: { base: string; mobile: boolean; visible: boolean; pid: string; qty: number; onPick: (id: string) => void; onAdd: () => void; onInc: () => void; onDec: () => void }) {
    const [open, setOpen] = useState(false)
    useEffect(() => { if (!visible) setOpen(false) }, [visible])
    const meta = OPTIONS[base]
    const chosen = meta.list.find((o) => o.id === pid) || meta.list[0]
    const p = PRODUCTS[pid]
    const select = (
        <div style={{ position: "relative", flex: mobile ? 1 : "none", width: mobile ? "auto" : 280, minWidth: 0 }}>
            {open && (
                <div role="listbox" style={{ position: "absolute", bottom: 56, left: 0, width: mobile ? "100%" : 300, minWidth: 260, background: C.white, border: "1px solid " + C.line, borderRadius: 12, padding: 4, boxShadow: "0 12px 32px rgba(15,31,27,.16)", boxSizing: "border-box" }}>
                    {meta.list.map((o) => {
                        const sel = o.id === chosen.id
                        return (
                            <button key={o.id} role="option" aria-selected={sel} disabled={o.soldOut} onClick={() => { onPick(o.id); setOpen(false) }} style={{ width: "100%", display: "flex", alignItems: "center", gap: 8, padding: "12px", border: 0, borderRadius: 8, background: sel ? C.mint : "transparent", cursor: o.soldOut ? "not-allowed" : "pointer", fontFamily: FONT, textAlign: "left" }}>
                                <span style={{ flex: 1, fontSize: 14, fontWeight: sel ? 600 : 400, color: o.soldOut ? C.muted : C.ink, textDecoration: o.soldOut ? "line-through" : "none" }}>{o.label}</span>
                                {o.soldOut ? <span style={{ fontSize: 13, color: C.rust }}>Sold out</span> : <span style={{ fontSize: 13, color: C.muted }}>{fmt(o.price)}</span>}
                                {sel && Icon.check(C.ink, 16)}
                            </button>
                        )
                    })}
                </div>
            )}
            <button aria-haspopup="listbox" aria-expanded={open} onClick={() => setOpen(!open)} style={{ width: "100%", height: 48, display: "flex", alignItems: "center", gap: 8, padding: "0 14px 0 16px", borderRadius: 24, border: open ? "1.5px solid " + C.ink : "1px solid #b9c2bd", background: C.white, cursor: "pointer", fontFamily: FONT, textAlign: "left", boxSizing: "border-box" }}>
                <span style={{ flex: 1, minWidth: 0, display: "flex", flexDirection: "column" }}>
                    <span style={{ fontSize: 11, color: C.muted, lineHeight: "14px" }}>{meta.label}</span>
                    <span style={{ fontSize: 14, color: C.ink, lineHeight: "18px", whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>{chosen.label}</span>
                </span>
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke={C.ink} strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" style={{ transform: open ? "rotate(180deg)" : "none", transition: "transform .18s" }}><path d="M6 9l6 6 6-6" /></svg>
            </button>
        </div>
    )
    const button = qty > 0
        ? <div style={{ width: mobile ? 128 : 210, flex: "none" }}><Stepper qty={qty} onInc={onInc} onDec={onDec} dark width="100%" height={48} /></div>
        : <button onClick={onAdd} style={{ width: mobile ? 128 : 210, flex: "none", height: 48, borderRadius: 24, border: 0, background: C.ink, color: C.white, fontSize: 13, fontWeight: 600, letterSpacing: ".04em", cursor: "pointer", fontFamily: FONT }}>ADD TO CART</button>
    const info = (
        <div style={{ display: "flex", alignItems: "center", gap: 12, flex: 1, minWidth: 0 }}>
            <Thumb pid={pid} size={mobile ? 52 : 64} />
            <div style={{ display: "flex", flexDirection: "column", gap: 2, minWidth: 0 }}>
                <span style={{ fontSize: 12, color: C.muted }}>{p.brand}</span>
                <span style={{ fontSize: 15, fontWeight: 600, color: C.ink, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>{p.name.split(" · ")[0]}</span>
                <Price value={p.price} size={15} />
            </div>
        </div>
    )
    return (
        <div aria-hidden={!visible} style={{ position: "fixed", left: "50%", bottom: 24, zIndex: 900, width: mobile ? "calc(100% - 32px)" : "min(880px, calc(100% - 48px))", transform: "translateX(-50%) translateY(" + (visible ? 0 : 16) + "px)", opacity: visible ? 1 : 0, pointerEvents: visible ? "auto" : "none", transition: "opacity .2s ease, transform .2s ease", fontFamily: FONT }}>
            <div style={{ background: C.white, border: "1px solid #e6e9e6", borderRadius: 12, padding: 12, boxShadow: "0 12px 32px rgba(15,31,27,.16)", display: "flex", flexDirection: mobile ? "column" : "row", alignItems: mobile ? "stretch" : "center", gap: mobile ? 12 : 16, boxSizing: "border-box" }}>
                {info}
                {mobile ? <div style={{ display: "flex", gap: 8, alignItems: "center" }}>{select}{button}</div> : <>{select}{button}</>}
            </div>
        </div>
    )
}

/**
 * Clickable prototype of Setinone.ae built from the Figma designs.
 * Product cards open one of the two product pages; Add to cart updates the bag drawer, header count and cart page.
 *
 * @framerSupportedLayoutWidth any
 * @framerSupportedLayoutHeight auto
 */
export default function SetinonePrototype(props: { style?: React.CSSProperties }) {
    const ref = useRef<HTMLDivElement>(null)
    const [vw, setVw] = useState(1200)
    const [page, setPage] = useState<Page>("home")
    const [cart, setCart] = useState<Line[]>([])
    const [drawer, setDrawer] = useState(false)
    const [added, setAdded] = useState<string | null>(null)
    const [optSel, setOptSel] = useState<Record<string, string>>({})
    const [barOn, setBarOn] = useState(false)

    useLayoutEffect(() => {
        const el = ref.current
        if (!el) return
        const first = el.getBoundingClientRect().width
        if (first > 0) setVw(first)
        if (typeof ResizeObserver === "undefined") return
        const ro = new ResizeObserver((entries) => { const w = entries[0].contentRect.width; if (w > 0) setVw(w) })
        ro.observe(el)
        return () => ro.disconnect()
    }, [])
    useEffect(() => {
        try { const s = window.localStorage.getItem("setinone-proto-cart"); if (s) setCart(JSON.parse(s)) } catch (e) { }
    }, [])
    useEffect(() => {
        try { window.localStorage.setItem("setinone-proto-cart", JSON.stringify(cart)) } catch (e) { }
    }, [cart])

    const mobile = vw < 810
    useEffect(() => {
        if (page !== "soto" && page !== "moors") { setBarOn(false); return }
        const g = PDP_GEOM[page][mobile ? "m" : "d"]
        const check = () => {
            const el = ref.current
            if (!el || typeof window === "undefined") return
            const s = el.getBoundingClientRect().width / g.w
            const top = el.getBoundingClientRect().top + window.scrollY
            const addBottom = top + (g.add[1] + g.add[3]) * s
            const footTop = top + (g.h - g.foot) * s
            const y = window.scrollY, vh = window.innerHeight
            setBarOn(y > addBottom && y + vh < footTop + 80)
        }
        check()
        window.addEventListener("scroll", check, { passive: true })
        window.addEventListener("resize", check)
        return () => { window.removeEventListener("scroll", check); window.removeEventListener("resize", check) }
    }, [page, mobile, vw])
    const count = cart.reduce((s, l) => s + l.qty, 0)
    const subtotal = cart.reduce((s, l) => s + l.qty * PRODUCTS[l.pid].price, 0)
    const qtyOf = (pid: string) => (cart.find((l) => l.pid === pid) || { qty: 0 }).qty

    const go = (p: Page) => { setPage(p); setDrawer(false); if (typeof window !== "undefined") window.scrollTo({ top: 0 }) }
    const add = (pid: string) => { setCart((c) => { const f = c.find((l) => l.pid === pid); return f ? c.map((l) => (l.pid === pid ? { ...l, qty: l.qty + 1 } : l)) : [...c, { pid, qty: 1 }] }); setAdded(pid); setDrawer(true) }
    const inc = (pid: string) => setCart((c) => c.map((l) => (l.pid === pid ? { ...l, qty: l.qty + 1 } : l)))
    const dec = (pid: string) => setCart((c) => c.flatMap((l) => (l.pid !== pid ? [l] : l.qty > 1 ? [{ ...l, qty: l.qty - 1 }] : [])))
    const removeLine = (pid: string) => setCart((c) => c.filter((l) => l.pid !== pid))
    const openBag = () => { setAdded(null); setDrawer(true) }

    const S = vw // render width
    let body: React.ReactNode = null

    if (page === "home" && !mobile) {
        body = (
            <ImagePage img={IMG.dHome} w={1440} h={11935} vw={S}>
                <Hot b={[60, 44, 230, 64]} label="Home" onClick={() => go("home")} />
                <Hot b={[1300, 48, 110, 56]} label="Bag" onClick={openBag} />
                <Badge x={1313} y={58} n={count} size={15} />
                {D_CARDS.map((c) => {
                    const q = qtyOf(c.pid)
                    return (
                        <React.Fragment key={c.pid + c.box[1]}>
                            <Hot b={[c.box[0], c.box[1], c.box[2], c.add[1] - c.box[1] - 4]} label={"Open " + PRODUCTS[c.pid].name} onClick={() => go(pageFor(c.pid))} />
                            {q > 0 ? (
                                <div style={{ position: "absolute", left: c.add[0], top: c.add[1], width: c.add[2], height: c.add[3] }}><Stepper qty={q} onInc={() => inc(c.pid)} onDec={() => dec(c.pid)} dark width="100%" height={c.add[3]} /></div>
                            ) : (
                                <Hot b={c.add} label={"Add " + PRODUCTS[c.pid].name + " to cart"} onClick={() => add(c.pid)} />
                            )}
                        </React.Fragment>
                    )
                })}
            </ImagePage>
        )
    } else if (page === "home" && mobile) {
        body = (
            <ImagePage img={IMG.mHome} w={390} h={11635} vw={S}>
                <Hot b={[100, 40, 190, 50]} label="Home" onClick={() => go("home")} />
                <Hot b={[334, 38, 52, 52]} label="Bag" onClick={openBag} />
                <Badge x={364} y={44} n={count} />
                {M_ROWS.map((r) => (
                    <div key={r.y} style={{ position: "absolute", left: 0, top: r.y, width: 390, height: r.h, background: C.white, overflowX: "auto", overflowY: "hidden", display: "flex", gap: 12, padding: "0 16px", boxSizing: "border-box", scrollbarWidth: "none" } as React.CSSProperties}>
                        {r.pids.map((pid, k) => <MobileCard key={pid} pid={pid} fast={!!r.mix[k]} qty={qtyOf(pid)} onOpen={() => go(pageFor(pid))} onAdd={() => add(pid)} onInc={() => inc(pid)} onDec={() => dec(pid)} />)}
                        <div style={{ width: 4, flex: "none" }} />
                    </div>
                ))}
            </ImagePage>
        )
    } else if (page === "soto" || page === "moors") {
        const d = page === "soto"
            ? (mobile ? { img: IMG.mSoto, w: 390, h: 9382, add: [178, 1217, 196, 54] as Box } : { img: IMG.dSoto, w: 1440, h: 7743, add: [911, 699, 450, 54] as Box })
            : (mobile ? { img: IMG.mMoors, w: 390, h: 9507, add: [178, 949, 196, 54] as Box } : { img: IMG.dMoors, w: 1440, h: 7955, add: [911, 458, 450, 54] as Box })
        body = (
            <ImagePage img={d.img} w={d.w} h={d.h} vw={S}>
                {mobile ? <Hot b={[100, 40, 190, 50]} label="Home" onClick={() => go("home")} /> : <Hot b={[60, 44, 230, 64]} label="Home" onClick={() => go("home")} />}
                {mobile ? <Hot b={[334, 38, 52, 52]} label="Bag" onClick={openBag} /> : <Hot b={[1290, 48, 120, 56]} label="Bag" onClick={openBag} />}
                {mobile ? <Badge x={364} y={44} n={count} /> : <Badge x={1316} y={58} n={count} size={15} />}
                {!mobile && <Hot b={[70, 185, 60, 40]} label="Home" onClick={() => go("home")} />}
                <Hot b={d.add} label="Add to cart" onClick={() => add(page)} />
            </ImagePage>
        )
    } else if (page === "checkout") {
        const d = mobile ? { img: IMG.mCheckout, w: 390, h: 4999, place: [32, 2944, 326, 56] as Box, back: [26, 168, 130, 40] as Box } : { img: IMG.dCheckout, w: 1440, h: 2429, place: [918, 858, 418, 56] as Box, back: [70, 180, 140, 44] as Box }
        body = (
            <ImagePage img={d.img} w={d.w} h={d.h} vw={S}>
                {mobile ? <Hot b={[100, 40, 190, 50]} label="Home" onClick={() => go("home")} /> : <Hot b={[640, 48, 200, 56]} label="Home" onClick={() => go("home")} />}
                {mobile ? <Hot b={[334, 38, 52, 52]} label="Bag" onClick={() => go("cart")} /> : <Hot b={[1300, 48, 110, 56]} label="Bag" onClick={() => go("cart")} />}
                {mobile ? <Badge x={364} y={44} n={count} /> : <Badge x={1315} y={58} n={count} size={15} />}
                <Hot b={d.back} label="Back to bag" onClick={() => go("cart")} />
                <Hot b={d.place} label="Place order" onClick={() => { setCart([]); go("order") }} />
            </ImagePage>
        )
    } else if (page === "order") {
        const d = mobile ? { img: IMG.mOrder, w: 390, h: 4730, cont: [16, 2246, 358, 106] as Box } : { img: IMG.dOrder, w: 1440, h: 3327, cont: [80, 1446, 357, 48] as Box }
        body = (
            <ImagePage img={d.img} w={d.w} h={d.h} vw={S}>
                {mobile ? <Hot b={[100, 40, 190, 50]} label="Home" onClick={() => go("home")} /> : <Hot b={[640, 48, 200, 56]} label="Home" onClick={() => go("home")} />}
                {mobile ? <Hot b={[334, 38, 52, 52]} label="Bag" onClick={() => go("cart")} /> : <Hot b={[1300, 48, 110, 56]} label="Bag" onClick={() => go("cart")} />}
                <Hot b={d.cont} label="Continue shopping" onClick={() => go("home")} />
            </ImagePage>
        )
    } else if (page === "cart") {
        const pad = mobile ? 16 : 80
        body = (
            <div style={{ fontFamily: FONT, color: C.ink }}>
                <Header mobile={mobile} vw={S} count={count} go={go} openBag={() => go("cart")} />
                <div style={{ padding: (mobile ? 24 : 24) + "px " + pad + "px " + (mobile ? 56 : 80) + "px", display: "flex", flexDirection: "column", gap: 24, maxWidth: 1440, margin: "0 auto", boxSizing: "border-box" }}>
                    <button onClick={() => go("home")} style={{ display: "flex", alignItems: "center", gap: 6, background: "none", border: 0, padding: 0, cursor: "pointer", fontSize: 14, fontWeight: 500, color: C.ink, fontFamily: FONT }}>{Icon.left()}Continue shopping</button>
                    <div style={{ fontSize: mobile ? 26 : 40, fontWeight: 600 }}>{count > 0 ? "Your bag (" + count + (count === 1 ? " item)" : " items)") : "Your bag"}</div>
                    {count === 0 ? (
                        <div style={{ border: "1px solid " + C.line, borderRadius: 10, padding: mobile ? "40px 16px" : "56px 40px", display: "flex", flexDirection: "column", alignItems: "center", gap: 12, textAlign: "center" }}>
                            {Icon.bag(C.ink, 44)}
                            <div style={{ fontSize: 22, fontWeight: 600 }}>Your bag is empty</div>
                            <div style={{ color: C.body, fontSize: 15, maxWidth: 420 }}>Nothing here yet. Find something you love: every product card on the home page opens a product page you can add from.</div>
                            <button onClick={() => go("home")} style={{ marginTop: 8, height: 48, padding: "0 28px", borderRadius: 24, border: 0, background: C.ink, color: C.white, fontSize: 15, fontWeight: 600, cursor: "pointer", fontFamily: FONT }}>Continue shopping</button>
                        </div>
                    ) : (
                        <div style={{ display: "flex", flexDirection: mobile ? "column" : "row", gap: mobile ? 24 : 40, alignItems: "flex-start" }}>
                            <div style={{ flex: 1, width: "100%", display: "flex", flexDirection: "column", gap: 12 }}>
                                <div style={{ display: "flex", alignItems: "center", gap: 10, background: C.mint, borderRadius: 8, padding: "12px 16px", fontSize: 14 }}>{Icon.truck(C.ink, 18)}<span><b>Free delivery and assembly</b> on this order, anywhere in the UAE</span></div>
                                {cart.map((l) => {
                                    const p = PRODUCTS[l.pid]
                                    return (
                                        <div key={l.pid} style={{ border: "1px solid " + C.line, borderRadius: 10, padding: 16, display: "flex", gap: 16, alignItems: "flex-start" }}>
                                            <div style={{ cursor: "pointer" }} onClick={() => go(l.pid === "soto" || l.pid === "moors" ? (l.pid as Page) : pageFor(l.pid))}><Thumb pid={l.pid} size={mobile ? 88 : 132} /></div>
                                            <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 6, minWidth: 0 }}>
                                                <div style={{ fontSize: 12, color: C.muted }}>{p.brand}</div>
                                                <div style={{ fontSize: 16, fontWeight: 600 }}>{p.name}</div>
                                                {p.fast && <div style={{ display: "flex", alignItems: "center", gap: 4, fontSize: 13, color: C.ok, fontWeight: 500 }}>{Icon.check(C.ok, 14)}In stock · delivery in 48 hours</div>}
                                                <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", gap: 12, flexWrap: "wrap", marginTop: 6 }}>
                                                    <Stepper qty={l.qty} onInc={() => inc(l.pid)} onDec={() => dec(l.pid)} />
                                                    <div style={{ display: "flex", flexDirection: "column", alignItems: "flex-end" }}><Price value={p.price * l.qty} size={17} />{l.qty > 1 && <span style={{ fontSize: 12, color: C.muted }}>{fmt(p.price)} each</span>}</div>
                                                </div>
                                                <button onClick={() => removeLine(l.pid)} style={{ alignSelf: "flex-start", display: "flex", alignItems: "center", gap: 5, background: "none", border: 0, padding: 0, cursor: "pointer", fontSize: 13, color: C.ink, textDecoration: "underline", fontFamily: FONT }}>{Icon.trash(C.ink, 14)}Remove</button>
                                            </div>
                                        </div>
                                    )
                                })}
                            </div>
                            <div style={{ width: mobile ? "100%" : 420, flex: "none" }}><Summary count={count} subtotal={subtotal} mobile={mobile} onContinue={() => go("checkout")} /></div>
                        </div>
                    )}
                </div>
                <ImagePage img={mobile ? IMG.mFooter : IMG.dFooter} w={mobile ? 390 : 1440} h={mobile ? 1520 : 1265} vw={S} />
            </div>
        )
    }

    const panelW = mobile ? S : Math.min(440, S)
    return (
        <div ref={ref} style={{ ...props.style, position: "relative", width: "100%", background: C.white, fontFamily: FONT }}>
            {body}
            {(page === "soto" || page === "moors") && (
                <FloatingBar base={page} mobile={mobile} visible={barOn && !drawer} pid={optSel[page] || page} qty={qtyOf(optSel[page] || page)}
                    onPick={(id) => setOptSel((o) => ({ ...o, [page]: id }))}
                    onAdd={() => add(optSel[page] || page)} onInc={() => inc(optSel[page] || page)} onDec={() => dec(optSel[page] || page)} />
            )}
            {drawer && (
                <div style={{ position: "fixed", inset: 0, zIndex: 1000, fontFamily: FONT }}>
                    <div onClick={() => setDrawer(false)} style={{ position: "absolute", inset: 0, background: "rgba(15,31,27,.5)" }} />
                    <div role="dialog" aria-label="Your bag" style={{ position: "absolute", top: mobile ? 48 : 0, right: 0, bottom: 0, width: panelW, background: C.white, display: "flex", flexDirection: "column", borderTopLeftRadius: mobile ? 16 : 0, borderTopRightRadius: mobile ? 16 : 0, boxShadow: "-8px 0 30px rgba(0,0,0,.15)" }}>
                        <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", padding: "16px 16px 12px 20px", borderBottom: "1px solid " + C.line }}>
                            <div style={{ fontSize: 20, fontWeight: 600, color: C.ink }}>Your bag ({count})</div>
                            <button onClick={() => setDrawer(false)} aria-label="Close" style={{ width: 40, height: 40, border: 0, background: "transparent", cursor: "pointer", display: "flex", alignItems: "center", justifyContent: "center" }}>{Icon.close()}</button>
                        </div>
                        <div style={{ flex: 1, overflowY: "auto", padding: "12px 20px", display: "flex", flexDirection: "column", gap: 12 }}>
                            {added && qtyOf(added) > 0 && <div style={{ display: "flex", alignItems: "center", gap: 8, background: C.mint, borderRadius: 8, padding: "10px 12px", fontSize: 14, color: C.ink }}>{Icon.check(C.ok, 16)}<span><b>{PRODUCTS[added].name.split(" · ")[0]}</b> was added to your bag.</span></div>}
                            {count === 0 ? (
                                <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10, padding: "48px 0", textAlign: "center", color: C.body }}>{Icon.bag(C.ink, 44)}<div style={{ fontSize: 20, fontWeight: 600, color: C.ink }}>Your bag is empty</div><div style={{ fontSize: 14 }}>Pieces you add will show here.</div><button onClick={() => go("home")} style={{ marginTop: 8, height: 44, padding: "0 24px", borderRadius: 22, border: 0, background: C.rust, color: C.white, fontWeight: 600, cursor: "pointer", fontFamily: FONT }}>Continue shopping</button></div>
                            ) : cart.map((l) => {
                                const p = PRODUCTS[l.pid]
                                return (
                                    <div key={l.pid} style={{ display: "flex", gap: 12, paddingBottom: 12, borderBottom: "1px solid " + C.line }}>
                                        <Thumb pid={l.pid} size={72} />
                                        <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 4, minWidth: 0 }}>
                                            <div style={{ display: "flex", justifyContent: "space-between", gap: 8 }}><div style={{ fontSize: 12, color: C.muted }}>{p.brand}</div><Price value={p.price * l.qty} size={14} /></div>
                                            <div style={{ fontSize: 15, fontWeight: 600, color: C.ink }}>{p.name}</div>
                                            <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginTop: 4 }}>
                                                <Stepper qty={l.qty} onInc={() => inc(l.pid)} onDec={() => dec(l.pid)} height={30} />
                                                <button onClick={() => removeLine(l.pid)} style={{ background: "none", border: 0, cursor: "pointer", fontSize: 13, textDecoration: "underline", color: C.ink, fontFamily: FONT }}>Remove</button>
                                            </div>
                                        </div>
                                    </div>
                                )
                            })}
                        </div>
                        {count > 0 && (
                            <div style={{ padding: "14px 20px 20px", borderTop: "1px solid " + C.line, display: "flex", flexDirection: "column", gap: 8 }}>
                                <div style={{ display: "flex", justifyContent: "space-between", fontSize: 14, color: C.body }}><span>Subtotal</span><Price value={subtotal} size={14} /></div>
                                <div style={{ display: "flex", justifyContent: "space-between", fontSize: 14, color: C.body }}><span>Delivery and assembly</span><span style={{ color: C.ink, fontWeight: 600 }}>Free</span></div>
                                <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", color: C.ink }}><span style={{ fontSize: 17, fontWeight: 600 }}>Total</span><Price value={subtotal} size={20} weight={700} /></div>
                                <div style={{ fontSize: 13, color: C.body }}>or 4 interest-free payments of <Price value={Math.round(subtotal / 4 * 100) / 100} size={13} /> with tabby or tamara</div>
                                <button onClick={() => go("checkout")} style={{ height: 50, borderRadius: 25, border: 0, background: C.rust, color: C.white, fontSize: 15, fontWeight: 600, cursor: "pointer", fontFamily: FONT, marginTop: 4 }}>Checkout · <Dirham size={12} color="#fff" />{fmt(subtotal)}</button>
                                <button onClick={() => go("cart")} style={{ height: 46, borderRadius: 23, border: "1px solid " + C.ink, background: C.white, color: C.ink, fontSize: 14, fontWeight: 600, cursor: "pointer", fontFamily: FONT }}>View bag</button>
                            </div>
                        )}
                    </div>
                </div>
            )}
        </div>
    )
}
