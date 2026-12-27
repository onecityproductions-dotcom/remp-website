// Turns Buildium's public listings page into plain data.
const NAMED = { amp: "&", quot: '"', apos: "'", lt: "<", gt: ">", nbsp: " " }
const decode = (s = "") =>
  s.replace(/&(?:#(\d+)|#x([0-9a-f]+)|(\w+));/gi, (m, d, h, n) =>
    d ? String.fromCodePoint(+d) : h ? String.fromCodePoint(parseInt(h, 16)) : NAMED[n] ?? m)
const text = (s = "") => decode(s.replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim()

export function parseListings(html, base) {
  const out = []
  for (const [, attrs, inner] of html.matchAll(/<a\b([^>]*\bfeatured-listing\b[^>]*)>([\s\S]*?)<\/a>/g)) {
    const attr = (n) => decode((attrs.match(new RegExp(`\\b${n}="([^"]*)"`)) || [])[1] || "")
    const cls = (n) => text((inner.match(new RegExp(`<(\\w+)[^>]*class="[^"]*${n}[^"]*"[^>]*>([\\s\\S]*?)</\\1>`)) || [])[2] || "")
    const id = (attr("href").match(/\/rentals\/(\d+)/) || [])[1]
    const rent = parseFloat(attr("data-rent"))
    const title = cls("featured-listing__title")
    if (!id || !title || !(rent > 0)) continue
    const img = decode((inner.match(/<img[^>]*\bsrc="([^"]+)"/) || [])[1] || "")
    out.push({
      id, title, rent,
      place: cls("featured-listing__address"),
      beds: parseFloat(attr("data-bedrooms")) || 0,
      baths: parseFloat(attr("data-bathrooms")) || 0,
      sqft: parseInt(attr("data-square-feet"), 10) || 0,
      available: cls("featured-listing__availability"),
      image: img ? new URL(img, base).href : "",
      details: `${base}/Resident/public/rentals/${id}`,
      ask: `${base}/Resident/rental-application/rfi?listingId=${id}`,
    })
  }
  return out
}
