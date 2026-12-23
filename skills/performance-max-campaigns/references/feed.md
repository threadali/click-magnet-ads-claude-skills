# Product feed checks for Shopping and Performance Max

Work in this order. Each step is wasted if the one above it is still broken.

## 1. Disapprovals and account issues

Start with the needs attention list in Merchant Center. Account level problems such as a misrepresentation flag, an unverified site or a missing returns policy come before any single product.

| Item or group | Status | Cause | Fix | Owner |
|---|---|---|---|---|

Usual causes are a price or stock mismatch with the page, a missing or invalid product identifier, an image that is too small or carries promotional text, missing delivery details, a restricted product and a landing page that does not load.

## 2. Feed, page and structured data agree

| Check | What must match |
|---|---|
| Price | The feed price, the price a buyer sees on the page, and the price in the page's product markup, in the same currency |
| Stock | The feed availability and what the page says |
| Sale price | A discount sits in the sale price field. The regular price field keeps the regular price |

Start with the products that get the most spend. When two sources disagree, report it and ask which is right.

## 3. Attributes present

| Attribute | Note |
|---|---|
| id, title, description, link, image link, availability, price | Needed for every product. The id never changes once set |
| brand | Needed for most products |
| gtin | Send it wherever the maker assigned one. Use mpn only when there is none |
| condition | For used or refurbished goods |
| colour, size, gender, age group, item group id | For clothing and anything sold in variants |
| product type | Your own category path. Reports and campaign splits use it |
| google product category | Where Google requires it |
| custom labels 0 to 4 | Margin band, best sellers, season, price band, stock priority |

A missing value is written as needs source. It is never filled with a guess.

## 4. Titles

Put the words people search for at the front, because long titles are cut off where the ad shows.

| Product kind | Order that tends to work |
|---|---|
| Branded goods people ask for by name | Brand, product type, key attribute, size or colour |
| Clothing | Brand, gender, product type, colour, size, material |
| Parts and accessories | Brand, part type, what it fits, specification, part number |
| Unbranded goods | Product type first, then the attribute buyers care about most |

- One key specification beats three.
- Colour and size in the title match the colour and size attributes.
- No promotional text, capitals for emphasis, symbols or emoji.
- A true short title beats a padded long one.

## 5. Claims and policy

Flag superlatives, guarantees, and health or money claims with no proof, plus trademark and restricted product risks. Report them. Do not delete them silently.

## 6. Structure from real fields

Build product groups and asset groups on product type, brand and custom labels, so bids and targets can follow margin.

## Done when

- Every disapproved product has a named cause and a fix.
- Price and stock mismatches are listed with the side that is right.
- Missing attributes are listed per product group.
- New titles are shown next to the old ones for approval.

Attribute rules change. This list reflects Merchant Center as of December 2026. Check the current product data specification before sending a feed change live.
