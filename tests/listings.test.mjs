import assert from "node:assert"
import { parseListings, availability } from "../netlify/lib/parse-listings.mjs"
const card = (id, rent, t) => `<a class="featured-listing accent-color-border-on-hover" href="/Resident/public/rentals/${id}" target="_self" data-bedrooms="2" data-bathrooms="1.5" data-rent="${rent}" data-square-feet="912" data-type="CondoTownhome" data-location="Tampa,FL|33613">
<div class="featured-listing__image-container"><img src="/Resident/api/public/files/download?fileName=a.jpg&amp;isPreview=true" class="featured-listing__image" alt="x"></div>
<div class="featured-listing__content"><h3 class="featured-listing__title">${t}</h3><p class="featured-listing__address">Tampa, FL 33613</p>
<p class="featured-listing__price accent-color">$1,399</p><p class="featured-listing__availability hide--mobile"> available December 1 </p></div></a>`
const r = parseListings(card(1, "1399.00", "Smith &amp; Main &#35;203") + card(2, "", "No rent") + card(3, "900.00", "B"), "https://x.test", new Date("2026-11-20"))
assert.equal(r.length, 2)
assert.deepEqual([r[0].title, r[0].rent, r[0].baths, r[0].place, r[0].available], ["Smith & Main #203", 1399, 1.5, "Tampa, FL 33613", "available December 1"])
assert.equal(r[0].image, "https://x.test/Resident/api/public/files/download?fileName=a.jpg&isPreview=true")
assert.deepEqual(parseListings("<h1>Rentals</h1>", "https://x.test"), [])
const d = new Date("2026-12-27T18:00Z")
assert.deepEqual(["available December 1", "available January 1", "available December 30", "available now", ""].map((x) => availability(x, d)), ["available now", "available January 1", "available December 30", "available now", ""])
const ny = new Date("2027-01-01T16:00Z")
assert.deepEqual(["available December 1", "available December 30", "available January 1", "available April 1", "available now"].map((x) => availability(x, ny)), ["available now", "available now", "available now", "available April 1", "available now"])
console.log("listings parser ok")
