# WordNest V7 launch checklist

## 1. Public identity and deployment
The supplied config is intentionally blank and preview noindex remains enabled. Supply your owned HTTPS hostname and monitored contact email. Connect the GitHub repository in Netlify, publish `site` and leave the build command blank (prebuilt HTML). Replace the old site folder including deletions. Add the domain under Netlify domain management and verify DNS and HTTPS.

Once the identity and site are ready, run `python scripts/configure-launch.py --site-url https://YOUR-OWN-DOMAIN --contact-email YOUR-PUBLIC-EMAIL --enable-indexing` using real values. Optional `--google-verification TOKEN` accepts the token from a Search Console HTML meta verification method. Commit config.json and the entire regenerated site folder. Never deploy placeholder values. Omit --enable-indexing for a private preview. No real domain or email is included in this package.

The production build generates self-referencing canonical tags, absolute sitemap URLs, robots.txt sitemap discovery and removes the preview noindex header. Continuation pages remain noindex, follow and are excluded from the sitemap. Check the canonical hostname, HTTP headers and sitemap on the actual deployment. `python scripts/check-live.py https://YOUR-OWN-DOMAIN` provides a basic HTTP smoke test. Check more redirects and actual filtered search results in a browser. Use https://pagespeed.web.dev/ on the homepage, Word Finder, Wordle Solver and representative long lists on mobile and desktop.

## 2. Search Console
Open https://search.google.com/search-console/ and add your domain property. Verify ownership using the DNS TXT record shown in your own account (or use URL-prefix property with HTML meta verification). Once verified, submit sitemap.xml, inspect important landing pages and check indexing reports. Monitor actual impressions and clicks before pruning more pages. Canonicals and a sitemap do not guarantee indexing.

## 3. GA4
Open https://analytics.google.com/ and create a property and web data stream for the actual domain. Save the issued G- measurement ID. Configure a consent mechanism appropriate to your users and applicable laws, update the privacy policy, and install the official Google tag only when that is ready. Verify page_view in Realtime and test consent behavior. Do not transmit rack contents, guesses, email addresses or other personal information; review automatic page URL collection and strip search query parameters before sending analytics. No GA4 tag is active in this package.

## 4. AdSense
Open https://adsense.google.com/ and add the actual site. Use the site verification method and publisher ID shown in your account. Review eligibility and policies; update your privacy policy and configure applicable consent, including Google's certified CMP requirements where applicable. Publish the real ads.txt line from your account if required. Submit for review and only enable ad serving after approval. Do not insert ads into search controls or disguise ads as results. No publisher ID or advertising code is included; approval is not guaranteed.

Official resources: https://docs.netlify.com/manage/routing/redirects/overview/ ; https://support.google.com/webmasters/answer/10267942 ; https://support.google.com/analytics/answer/9304153 ; https://support.google.com/adsense/answer/12169212 .
