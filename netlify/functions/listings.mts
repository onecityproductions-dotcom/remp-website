// Live rental listings, read from REMP's own public Buildium listings page.
// No login or API key is used. When a home is listed, changed or unlisted in Buildium, the site follows.
import type { Config } from "@netlify/functions"
import { parseListings } from "../lib/parse-listings.mjs"

const BASE = "https://realestatemanagementpartnersllc.managebuilding.com"

const reply = (body: unknown, cache: string) =>
  Response.json(body, {
    headers: { "Cache-Control": "public, max-age=60", "Netlify-CDN-Cache-Control": cache },
  })

export default async () => {
  try {
    const res = await fetch(`${BASE}/Resident/public/rentals`, {
      headers: { Accept: "text/html", "User-Agent": "REMP website listings sync" },
      signal: AbortSignal.timeout(8000),
    })
    if (!res.ok) throw new Error(`Buildium returned ${res.status}`)
    const html = await res.text()
    const listings = parseListings(html, BASE)
    // An empty result is only trusted if the page still looks like the listings page.
    if (!listings.length && !/Rentals/i.test(html)) throw new Error("Unexpected page")
    return reply({ available: true, listings }, "public, durable, s-maxage=900, stale-while-revalidate=86400")
  } catch (err) {
    console.log("Buildium listings error", err)
    return reply({ available: false, listings: [] }, "public, s-maxage=60")
  }
}

export const config: Config = { path: "/api/listings", method: "GET" }
