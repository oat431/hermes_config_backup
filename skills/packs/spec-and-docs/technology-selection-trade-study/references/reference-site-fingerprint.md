# Reading a reference site

Use the browser tools on the page. Look only at what the site serves to everyone.

When the client supplies a reference site, inspect its live stack. Their own
example is the strongest possible evidence and it costs one tool call:

```js
// what platform / plugins / analytics are actually running
[...document.querySelectorAll('script[src],link[href]')]
  .map(e => e.src || e.href)
  .filter(u => /wp-content|wp-includes|\/_next\/|cdn\.shopify|sites\/default|static\//.test(u))
  .slice(0, 20)
```

Then read `document.querySelector('meta[name=generator]')?.content`, the
`?ver=` query strings (often the CMS version), `<link rel="https://api.w.org/">`
and `/xmlrpc.php` (WordPress), and `<meta property="og:locale">` for the
content language.

**Mine the reference for requirements the client did not state.** Read the nav,
category URLs, author bylines, and permalink shape:

| What you see | Requirement it implies |
|---|---|
| A category named after a brand | Advertiser-branded channel pages — monetization, not taxonomy |
| Advertorial-style posts | Sponsored-content type + disclosure handling |
| Every post by one author account | No editorial roles configured; attribution + security gap |
| `/2026/10/24/164712` style URLs | Numeric permalinks, no keywords — an SEO defect to fix regardless of platform |
| No paywall or member area | Revenue is advertising, not subscriptions |

Requirements stated by the client are often narrower than the reference
implies. Trust the reference; quote it back to them.