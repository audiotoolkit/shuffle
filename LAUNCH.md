# WordNest V9 launch checklist

## 1. Production deployment and indexing
Indexing is enabled in config.json. Connect the entire GitHub repository to Netlify and use the included netlify.toml (build: python3 build.py; publish: site). The build uses the site_url in config.json if provided, otherwise Netlify's URL environment variable. On production deploys, this generates canonical tags, an absolute sitemap.xml and robots.txt sitemap discovery. Preview and branch builds are noindex; 35 continuation pages stay noindex on all builds. The prebuilt site permits indexing, but has no absolute sitemap/canonical because no real hostname was supplied.

Set your preferred HTTPS domain and public contact email using the following command once available: `python scripts/configure-launch.py --site-url https://YOUR-OWN-DOMAIN --contact-email YOUR-PUBLIC-EMAIL --enable-indexing`. Optional `--google-verification TOKEN` accepts Search Console's meta verification token. Commit config.json and the regenerated site. Do not use placeholder values on a live site. Verify your domain and HTTPS in Netlify, and rebuild after domain changes if relying on the automatic URL. Verify the live site, robots.txt, sitemap.xml and HTTP headers. Run `python scripts/check-live.py https://YOUR-OWN-DOMAIN` for a basic post-deployment check. No live deployment or ownership verification has been performed.

## 2. Search Console
Open https://search.google.com/search-console/ and add your domain property. Verify ownership using the DNS TXT record shown in your own account (or use URL-prefix property with HTML meta verification). Once verified, submit sitemap.xml, inspect important landing pages and check indexing reports. Monitor actual impressions and clicks before pruning more pages. Canonicals and a sitemap do not guarantee indexing.

## 3. GA4
Open https://analytics.google.com/ and create a property and web data stream for the actual domain. Save the issued G- measurement ID. Configure a consent mechanism appropriate to your users and applicable laws, update the privacy policy, and install the official Google tag only when that is ready. Verify page_view in Realtime and test consent behavior. Do not transmit rack contents, guesses, email addresses or other personal information; review automatic page URL collection and strip search query parameters before sending analytics. No GA4 tag is active in this package.

## 4. AdSense
Open https://adsense.google.com/ and add the actual site. Use the site verification method and publisher ID shown in your account. Review eligibility and policies; update your privacy policy and configure applicable consent, including Google's certified CMP requirements where applicable. Publish the real ads.txt line from your account if required. Submit for review and only enable ad serving after approval. Do not insert ads into search controls or disguise ads as results. No publisher ID or advertising code is included; approval is not guaranteed.

Official resources: https://docs.netlify.com/manage/routing/redirects/overview/ ; https://support.google.com/webmasters/answer/10267942 ; https://support.google.com/analytics/answer/9304153 ; https://support.google.com/adsense/answer/12169212 .
