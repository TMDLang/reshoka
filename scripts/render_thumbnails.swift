#!/usr/bin/env swift
// Re:shōka YouTube Thumbnail Renderer (1280x720 PNG)
//
// Usage (single thumbnail):
//   swift scripts/render_thumbnails.swift \
//     --bg path/to/illustration.jpg \
//     --out path/to/output.png \
//     --year 1929 \
//     --title "臺灣の歌" \
//     --subtitle "臺灣之歌" \
//     --credits "内田隆 詞 ／ 信時潔 曲" \
//     --source "《臺灣の歌》昭和四年・御大典記念" \
//     --scrim "#0F2421" \
//     --accent "#EBC26B"
//
// Usage (batch JSON):
//   swift scripts/render_thumbnails.swift --batch thumbnails.json --out-dir out/
//
// Batch JSON format: array of objects with keys:
//   bg (required), out (required, relative to --out-dir unless absolute),
//   year, title (required), subtitle (optional), titleSize (optional, auto-sized),
//   credits, source, scrim (hex, optional), accent (hex, optional), tag (optional).

import AppKit
import CoreGraphics
import Foundation

struct SongCard: Codable {
    let bg: String
    let out: String
    let year: String
    let title: String
    let subtitle: String?
    let titleSize: CGFloat?
    let credits: String
    let source: String
    let scrim: String?
    let accent: String?
    let tag: String?
}

let W: CGFloat = 1280
let H: CGFloat = 720
let defaultTag = "日治時期臺灣歷史歌謠復原計畫"

func parseHexRGB(_ hex: String?, fallback: (CGFloat, CGFloat, CGFloat)) -> (CGFloat, CGFloat, CGFloat) {
    guard var s = hex?.trimmingCharacters(in: .whitespacesAndNewlines) else { return fallback }
    if s.hasPrefix("#") { s.removeFirst() }
    guard s.count == 6, let val = UInt32(s, radix: 16) else { return fallback }
    let r = CGFloat((val >> 16) & 0xFF) / 255.0
    let g = CGFloat((val >> 8) & 0xFF) / 255.0
    let b = CGFloat(val & 0xFF) / 255.0
    return (r, g, b)
}

func autoTitleSize(for title: String) -> CGFloat {
    switch title.count {
    case 0...2: return 140
    case 3: return 124
    case 4: return 108
    case 5: return 102
    case 6: return 88
    default: return 76
    }
}

func makeFont(name: String, size: CGFloat, fallbackWeight: NSFont.Weight = .regular) -> NSFont {
    if let f = NSFont(name: name, size: size) {
        return f
    }
    return NSFont.systemFont(ofSize: size, weight: fallbackWeight)
}

func renderCard(_ card: SongCard, outDir: String?) -> Bool {
    guard let srcImage = NSImage(contentsOfFile: card.bg),
          let cgSrc = srcImage.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
        fputs("ERROR: Could not load background image: \(card.bg)\n", stderr)
        return false
    }

    let rep = NSBitmapImageRep(
        bitmapDataPlanes: nil,
        pixelsWide: Int(W),
        pixelsHigh: Int(H),
        bitsPerSample: 8,
        samplesPerPixel: 4,
        hasAlpha: true,
        isPlanar: false,
        colorSpaceName: .deviceRGB,
        bytesPerRow: 0,
        bitsPerPixel: 0
    )!
    rep.size = NSSize(width: W, height: H)

    let scrimRGB = parseHexRGB(card.scrim, fallback: (0.07, 0.11, 0.17))
    let accentRGB = parseHexRGB(card.accent, fallback: (0.90, 0.72, 0.40))
    let titleSize = card.titleSize ?? autoTitleSize(for: card.title)

    NSGraphicsContext.saveGraphicsState()
    let nsCtx = NSGraphicsContext(bitmapImageRep: rep)!
    NSGraphicsContext.current = nsCtx
    let ctx = nsCtx.cgContext
    ctx.interpolationQuality = .high
    ctx.setShouldAntialias(true)
    ctx.setShouldSmoothFonts(true)

    // 1. Full-bleed background (aspect-fill crop)
    let srcW = CGFloat(cgSrc.width)
    let srcH = CGFloat(cgSrc.height)
    let scale = max(W / srcW, H / srcH)
    let drawW = srcW * scale
    let drawH = srcH * scale
    let drawX = (W - drawW) / 2.0
    let drawY = (H - drawH) / 2.0
    ctx.draw(cgSrc, in: CGRect(x: drawX, y: drawY, width: drawW, height: drawH))

    // 2. Smooth horizontal atmospheric scrim on left side
    let cs = CGColorSpaceCreateDeviceRGB()
    let (sr, sg, sb) = scrimRGB
    let scrimColors = [
        CGColor(colorSpace: cs, components: [sr, sg, sb, 0.86])!,
        CGColor(colorSpace: cs, components: [sr, sg, sb, 0.72])!,
        CGColor(colorSpace: cs, components: [sr, sg, sb, 0.42])!,
        CGColor(colorSpace: cs, components: [sr, sg, sb, 0.12])!,
        CGColor(colorSpace: cs, components: [sr, sg, sb, 0.00])!
    ] as CFArray
    let scrimLocs: [CGFloat] = [0.0, 0.28, 0.48, 0.64, 0.78]
    if let grad = CGGradient(colorsSpace: cs, colors: scrimColors, locations: scrimLocs) {
        ctx.drawLinearGradient(
            grad,
            start: CGPoint(x: 0, y: H / 2),
            end: CGPoint(x: W, y: H / 2),
            options: []
        )
    }

    // Subtle bottom vignette for crisp credits readability
    let botColors = [
        CGColor(colorSpace: cs, components: [sr, sg, sb, 0.48])!,
        CGColor(colorSpace: cs, components: [sr, sg, sb, 0.00])!
    ] as CFArray
    if let botGrad = CGGradient(colorsSpace: cs, colors: botColors, locations: [0.0, 0.32]) {
        ctx.drawLinearGradient(
            botGrad,
            start: CGPoint(x: W / 2, y: 0),
            end: CGPoint(x: W / 2, y: H),
            options: []
        )
    }

    // 3. Museum bookplate hairline border & corner ticks
    let inset: CGFloat = 26
    let frameRect = CGRect(x: inset, y: inset, width: W - inset * 2, height: H - inset * 2)
    ctx.setStrokeColor(CGColor(colorSpace: cs, components: [0.96, 0.92, 0.82, 0.36])!)
    ctx.setLineWidth(1.5)
    ctx.stroke(frameRect)

    let tick: CGFloat = 14
    let (ar, ag, ab) = accentRGB
    ctx.setStrokeColor(CGColor(colorSpace: cs, components: [ar, ag, ab, 0.85])!)
    ctx.setLineWidth(2.5)
    let corners: [(CGFloat, CGFloat, CGFloat, CGFloat)] = [
        (inset, inset, 1, 1),
        (W - inset, inset, -1, 1),
        (inset, H - inset, 1, -1),
        (W - inset, H - inset, -1, -1)
    ]
    for (cx, cy, dx, dy) in corners {
        ctx.move(to: CGPoint(x: cx, y: cy + dy * tick))
        ctx.addLine(to: CGPoint(x: cx, y: cy))
        ctx.addLine(to: CGPoint(x: cx + dx * tick, y: cy))
        ctx.strokePath()
    }

    let softShadow = NSShadow()
    softShadow.shadowColor = NSColor(calibratedRed: 0, green: 0, blue: 0, alpha: 0.62)
    softShadow.shadowOffset = NSSize(width: 0, height: -3)
    softShadow.shadowBlurRadius = 14

    let subtleShadow = NSShadow()
    subtleShadow.shadowColor = NSColor(calibratedRed: 0, green: 0, blue: 0, alpha: 0.55)
    subtleShadow.shadowOffset = NSSize(width: 0, height: -2)
    subtleShadow.shadowBlurRadius = 8

    let leftX: CGFloat = 76
    let ivory = NSColor(calibratedRed: 0.985, green: 0.965, blue: 0.92, alpha: 1.0)
    let warmGold = NSColor(calibratedRed: 0.93, green: 0.79, blue: 0.49, alpha: 1.0)
    let softCream = NSColor(calibratedRed: 0.91, green: 0.87, blue: 0.80, alpha: 0.95)
    let mutedSand = NSColor(calibratedRed: 0.82, green: 0.79, blue: 0.73, alpha: 0.90)

    // 4. Top series eyebrow
    let topY: CGFloat = H - 108
    ctx.setFillColor(CGColor(colorSpace: cs, components: [0.82, 0.28, 0.20, 0.96])!)
    ctx.fill(CGRect(x: leftX, y: topY + 4, width: 6, height: 30))

    let brandFont = makeFont(name: "Baskerville-SemiBold", size: 25, fallbackWeight: .semibold)
    let yearFont = makeFont(name: "Baskerville-Bold", size: 28, fallbackWeight: .bold)

    let brandStr = NSMutableAttributedString()
    brandStr.append(NSAttributedString(string: "RE:SHŌKA", attributes: [
        .font: brandFont,
        .foregroundColor: ivory,
        .kern: 3.5,
        .shadow: subtleShadow
    ]))
    if !card.year.isEmpty {
        brandStr.append(NSAttributedString(string: "   ·   ", attributes: [
            .font: brandFont,
            .foregroundColor: warmGold,
            .shadow: subtleShadow
        ]))
        brandStr.append(NSAttributedString(string: card.year, attributes: [
            .font: yearFont,
            .foregroundColor: warmGold,
            .kern: 2.0,
            .shadow: subtleShadow
        ]))
    }
    brandStr.draw(at: NSPoint(x: leftX + 22, y: topY + 2))

    // 5. Main Song Title (Hiragino Mincho ProN W6)
    let titleFont = makeFont(name: "HiraMinProN-W6", size: titleSize, fallbackWeight: .bold)
    let titleStr = NSAttributedString(string: card.title, attributes: [
        .font: titleFont,
        .foregroundColor: ivory,
        .kern: 4.0,
        .shadow: softShadow
    ])
    let hasSub = (card.subtitle != nil && !(card.subtitle?.isEmpty ?? true))
    let titleBaselineY: CGFloat = hasSub ? (H - 360) : (H - 390)
    titleStr.draw(at: NSPoint(x: leftX - 4, y: titleBaselineY))

    var dividerY: CGFloat = titleBaselineY - 46
    if let sub = card.subtitle, !sub.isEmpty {
        let subFont = makeFont(name: "HiraMinProN-W3", size: 42, fallbackWeight: .regular)
        let subStr = NSAttributedString(string: sub, attributes: [
            .font: subFont,
            .foregroundColor: warmGold,
            .kern: 6.0,
            .shadow: subtleShadow
        ])
        subStr.draw(at: NSPoint(x: leftX, y: titleBaselineY - 68))
        dividerY = titleBaselineY - 104
    }

    // 6. Accent divider
    ctx.setFillColor(CGColor(colorSpace: cs, components: [ar, ag, ab, 0.92])!)
    ctx.fill(CGRect(x: leftX, y: dividerY, width: 112, height: 3))

    // 7. Credits & Source metadata
    let creditsFont = makeFont(name: "HiraMinProN-W6", size: 30, fallbackWeight: .semibold)
    NSAttributedString(string: card.credits, attributes: [
        .font: creditsFont,
        .foregroundColor: softCream,
        .kern: 1.5,
        .shadow: subtleShadow
    ]).draw(at: NSPoint(x: leftX, y: dividerY - 58))

    let sourceFont = makeFont(name: "HiraMinProN-W3", size: 22, fallbackWeight: .regular)
    NSAttributedString(string: card.source, attributes: [
        .font: sourceFont,
        .foregroundColor: mutedSand,
        .kern: 1.0,
        .shadow: subtleShadow
    ]).draw(at: NSPoint(x: leftX, y: dividerY - 98))

    // 8. Bottom-left archive tag
    let tagText = card.tag ?? defaultTag
    if !tagText.isEmpty {
        let tagFont = makeFont(name: "HiraMinProN-W3", size: 17, fallbackWeight: .regular)
        NSAttributedString(string: tagText, attributes: [
            .font: tagFont,
            .foregroundColor: NSColor(calibratedRed: 0.85, green: 0.80, blue: 0.72, alpha: 0.78),
            .kern: 3.0,
            .shadow: subtleShadow
        ]).draw(at: NSPoint(x: leftX, y: 54))
    }

    NSGraphicsContext.restoreGraphicsState()

    let outPath: String
    if card.out.hasPrefix("/") || outDir == nil {
        outPath = card.out
    } else {
        outPath = "\(outDir!)/\(card.out)"
    }
    let outURL = URL(fileURLWithPath: outPath)
    try? FileManager.default.createDirectory(
        at: outURL.deletingLastPathComponent(),
        withIntermediateDirectories: true
    )

    guard let pngData = rep.representation(using: .png, properties: [:]) else {
        fputs("ERROR: Failed to encode PNG for \(outPath)\n", stderr)
        return false
    }
    do {
        try pngData.write(to: outURL)
        print("WROTE \(outPath) (\(pngData.count / 1024) KB)")
        return true
    } catch {
        fputs("ERROR: Failed to write \(outPath): \(error)\n", stderr)
        return false
    }
}

func parseArgs() -> [String: String] {
    var result: [String: String] = [:]
    let args = Array(CommandLine.arguments.dropFirst())
    var i = 0
    while i < args.count {
        let key = args[i]
        if key.hasPrefix("--") && i + 1 < args.count {
            result[String(key.dropFirst(2))] = args[i + 1]
            i += 2
        } else {
            i += 1
        }
    }
    return result
}

let opts = parseArgs()

if let batchPath = opts["batch"] {
    do {
        let data = try Data(contentsOf: URL(fileURLWithPath: batchPath))
        let cards = try JSONDecoder().decode([SongCard].self, from: data)
        var ok = true
        for card in cards {
            if !renderCard(card, outDir: opts["out-dir"]) {
                ok = false
            }
        }
        exit(ok ? 0 : 1)
    } catch {
        fputs("ERROR: Failed to read batch JSON \(batchPath): \(error)\n", stderr)
        exit(1)
    }
} else if let bg = opts["bg"], let out = opts["out"], let title = opts["title"] {
    let titleSize = opts["title-size"].flatMap { Double($0) }.map { CGFloat($0) }
    let card = SongCard(
        bg: bg,
        out: out,
        year: opts["year"] ?? "",
        title: title,
        subtitle: opts["subtitle"],
        titleSize: titleSize,
        credits: opts["credits"] ?? "",
        source: opts["source"] ?? "",
        scrim: opts["scrim"],
        accent: opts["accent"],
        tag: opts["tag"]
    )
    exit(renderCard(card, outDir: nil) ? 0 : 1)
} else {
    fputs("""
    Usage:
      Single: swift scripts/render_thumbnails.swift --bg <img.jpg> --out <out.png> --year 1929 --title "臺灣の歌" [--subtitle "臺灣之歌"] --credits "内田隆 詞 ／ 信時潔 曲" --source "《臺灣の歌》昭和四年" [--title-size 108] [--scrim "#0F2421"] [--accent "#EBC26B"] [--tag "..."]
      Batch:  swift scripts/render_thumbnails.swift --batch <cards.json> [--out-dir <dir>]
    \n
    """, stderr)
    exit(1)
}
