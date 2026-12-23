---
name: conversion-tracking-setup
description: Set up conversion tracking for Google Ads and Meta Ads so leads and sales are counted once and proven with a real test, covering conversion actions, enhanced conversions, consent mode, the Meta Pixel with the Conversions API and event matching, phone calls, forms and offline or CRM conversions. Use when asked to set up Google Ads conversion tracking, install the Meta Pixel or Facebook Pixel, set up the Conversions API or CAPI, track form submissions, phone calls or purchases from ads, set up enhanced conversions, import offline conversions, or prepare tracking before launching a campaign.
metadata:
  version: 1.0.0
---

# Conversion tracking setup

Ad platforms steer spend toward whatever they are told is a conversion. Tell them the wrong thing and they will find more of the wrong thing. This skill plans tracking around real outcomes and does not call the job done until a test conversion has been seen arriving.

**Source.** Built from the field method of Ali Sheikh ([rankarrow.com](https://rankarrow.com)), refined on real client work.

## The method
1. **Name the kind of conversion.** Leads and purchases break in different ways. A lead often exists only in the browser at the moment a form succeeds, so the risk is counting clicks or page views that are not leads. A purchase has an order record in the store, so the risk is a wrong value, a double count on reload or a missing server copy.
2. **Map every conversion moment.**

   | Moment | Where it happens | How success can be detected |
   |---|---|---|
   | Form sent | Site form, embedded form tool, popup | A success event from the form, or a thank you page only reachable after sending |
   | Phone call | Tap on a number, call from the ad | Call tracking with a minimum length |
   | Booking or chat | A third party tool, often on another domain | The tool's own integration or a webhook |
   | Purchase | Checkout | The order confirmation with value, currency and order ID |
   | Qualified or closed lead | The CRM, days later | An upload or sync back to the ad platform |

3. **Find out what the site runs.** The site platform, the tag manager, the form and booking tools, the consent banner and the CRM. Prefer a platform's built in integration where one exists. Use a tag manager for custom sites.
4. **Plan the Google Ads side.** One conversion action per real outcome. Real outcomes are primary, helper events are secondary. Count one per click for leads and every for purchases. Pass value and currency for sales. Turn on enhanced conversions, add consent mode where the law asks for consent, keep auto tagging on, and choose either the Google tag or the analytics import as the primary source for an outcome, never both.
5. **Plan the Meta side.** The Pixel with standard events such as Lead and Purchase with value and currency. The Conversions API sending the same events from the server. The same event name and event ID on both copies so Meta counts one. Customer details hashed and sent as consent allows. The domain verified.
6. **Close the loop for lead businesses.** Send qualified and closed leads back from the CRM with the click ID or hashed contact details, so bidding can learn which leads became customers.
7. **Test with a real conversion.** Use the tag preview and Meta's test events view, then send one real test lead or place one test order. Confirm it in the tag tool, in the ad platform and in the business's own records. Platform reports can lag by hours, so say when the check was made. If a test cannot be run safely, say plainly what stays unproven.
8. **Write the tracking sheet.** One row per conversion with the trigger, tag, platform action, value, primary or secondary, and the date it was tested and by whom.

## Output format
The conversion map. The plan per platform with settings. Step by step install notes for the site's own tools. The test plan and its results, each marked as seen in a test, seen in the account, reported by the person or not checked. The tracking sheet. The open items.

## Worked example
The tracking sheet for a made up desk shop on a hosted store platform, after the test.

| Conversion | Trigger | Tag | Platform action | Value | Used for bidding | Tested |
|---|---|---|---|---|---|---|
| Purchase | Order confirmation with an order ID | Google tag through the store's own integration | Google Ads purchase, count every | Order total and currency | Primary | 2 December 2026. Test order seen in the tag preview, in the store, and in Google Ads the next morning |
| Purchase | The same order with one event ID | Pixel and Conversions API through the store's integration | Meta Purchase | Order total and currency | Primary | 2 December 2026. One event in the test events view, shown as received from browser and server and counted once |
| Add to cart | An add to cart that succeeds | The same integrations | Google Ads add to cart and Meta AddToCart | None | Secondary | Seen in the tag preview only |
| Phone call | A call from the site of 60 seconds or more | Call tracking number | Google Ads calls from website | None | Secondary | Not checked. No test call was made |

The sheet says what is proven and what is not. The purchase rows were seen in a test, the add to cart row was seen only in the preview, and the phone call row is open. The answer lists that open item at the end with who will make the test call.

## Check before you send
- Every real outcome has one row and one primary action per platform, never two.
- Each row fires on success and not on a click or a page view.
- Each row is marked as seen in a test, seen in the account, reported by the person or not checked.
- The test used made up details, and no customer data is in the answer.
- Consent handling is stated for the countries the site serves.

## Rules that matter
- A conversion fires on success, never on a button click or a form view.
- One outcome is counted once per platform. Two tags for the same outcome is the most common fault.
- Personal data is sent only with consent and in the hashed form the platform asks for. Health, financial and other sensitive details are never sent as event data.
- Do not ask for real customer details in the chat. Use test data.
- Tag names and screens change. Confirm the current steps in the platform's help pages.
- Nothing is published in a tag manager or changed in an account without approval.
