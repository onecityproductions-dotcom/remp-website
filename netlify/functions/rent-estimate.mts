// Instant rent estimate for the owner lead form, powered by RentCast.
// The API key lives only in the Netlify environment variable RENTCAST_API_KEY.
// A monthly cap keeps usage inside RentCast's free plan (50 lookups/month) so the account is never billed.
import type { Config, Context } from "@netlify/functions"
import { getStore } from "@netlify/blobs"

const MONTHLY_CAP = 40 // leaves headroom under the free plan's 50 requests

const TYPES: Record<string, string> = {
  "Single-family home": "Single Family",
  "Condo or townhome": "Condo",
  "Duplex to fourplex": "Multi-Family",
  "Small apartment building": "Apartment",
}

const unavailable = (reason: string, status = 200) => Response.json({ available: false, reason }, { status })

export default async (req: Request, context: Context) => {
  const apiKey = Netlify.env.get("RENTCAST_API_KEY")
  if (!apiKey) return unavailable("not_configured")

  let body: Record<string, unknown>
  try {
    body = await req.json()
  } catch {
    return unavailable("bad_request", 400)
  }

  const address = String(body.address ?? "").trim().slice(0, 200)
  if (address.length < 8) return unavailable("bad_request", 400)

  // Monthly usage cap (counted before the lookup, so failed lookups also count).
  const month = new Date().toISOString().slice(0, 7)
  const usage = getStore({ name: "rentcast-usage", consistency: "strong" })
  const used = Number((await usage.get(month)) ?? 0)
  if (used >= MONTHLY_CAP) return unavailable("monthly_limit")
  await usage.set(month, String(used + 1))

  const params = new URLSearchParams({ address, compCount: "10" })
  const type = TYPES[String(body.property_type ?? "")]
  if (type) params.set("propertyType", type)
  const beds = parseFloat(String(body.bedrooms ?? ""))
  const baths = parseFloat(String(body.bathrooms ?? ""))
  if (!Number.isNaN(beds)) params.set("bedrooms", String(beds))
  if (!Number.isNaN(baths)) params.set("bathrooms", String(baths))

  try {
    const res = await fetch(`https://api.rentcast.io/v1/avm/rent/long-term?${params}`, {
      headers: { "X-Api-Key": apiKey, Accept: "application/json" },
    })
    if (!res.ok) {
      console.log("RentCast lookup failed", res.status)
      return unavailable("lookup_failed")
    }
    const data = await res.json()
    if (!data || typeof data.rent !== "number") return unavailable("no_estimate")
    return Response.json({
      available: true,
      rent: Math.round(data.rent),
      low: Math.round(data.rentRangeLow ?? data.rent),
      high: Math.round(data.rentRangeHigh ?? data.rent),
      comps: Array.isArray(data.comparables) ? data.comparables.length : 0,
    })
  } catch (err) {
    console.log("RentCast error", err)
    return unavailable("lookup_failed")
  }
}

export const config: Config = {
  path: "/api/rent-estimate",
  method: "POST",
  rateLimit: { windowLimit: 5, windowSize: 60, aggregateBy: ["ip", "domain"] },
}
