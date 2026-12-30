# Privacy Policy

Applies to the SortUp app and the sortup.ch website. Last updated: 30 December 2026.

## 1. Who is responsible?

The controller responsible for processing your personal data is:

Sören Rechberger, sole proprietor<br>
Büelhofstrasse 44<br>
8405 Winterthur<br>
Switzerland<br>
E-mail: <support@sortup.ch>

We process personal data in accordance with the Swiss Federal Act on Data Protection (FADP).

## 2. Summary

- SortUp does not require a user account and contains no advertising tracking.
- We record which functions of the app are used and where it crashes or errors occur. Your cards, your images and the value of your collection are not included. You can switch this off when the notice first appears and at any time in the settings under "Usage statistics".
- We evaluate how subscriptions develop and whether they were started with a promo code. Your name, your e-mail address and your payment data are not included.
- On our website we count visits and clicks on the store links, without cookies and without recognising you.
- SortUp currently shows no advertising. Before we introduce advertising, we will update this privacy policy.
- The app only processes the camera image temporarily on your device during the scan. No photo or video files are created, stored or uploaded.
- The app stores your collection, your sessions and your settings on your device. They may end up in the device backup of your Google or Apple account, but this does not protect against loss in every case (see section 3). We do not operate a server of our own on which your collection is stored.
- Data are passed on to third parties mainly in these cases: when downloading card, price and exchange-rate data, when retrieving the latest version number, with technical diagnostic data of the text recognition (Google ML Kit), with purchases via Google or Apple and the evaluation of subscriptions, with the usage statistics and crash reports (Google Firebase), when you visit the website and when you send us feedback or write to us. Details are in section 3.

## 3. Which data we process and why

### Camera and scans

The app asks for camera permission at the first scan. During the scan, it processes the individual camera frames temporarily in your device's memory. No photo or video files are created, stored or uploaded. The app stores the results (recognised cards, estimated prices, piles, sessions, settings) locally on your device. It also stores locally when you accepted the terms of use and acknowledged the privacy policy, and whether the usage statistics are switched on. On Android, it also remembers whether and with which promo code you started a free week on this device, together with a random number (see ["Purchases and subscriptions"](#kaeufe-und-abos)). You delete these data in the app or by uninstalling the app. What ends up in backups is described below under ["Backups, backup file and sharing"](#backups-und-teilen).

### Free scan counter

In the free version, the app counts how many scans you have made in the current 7-day period. Only the period and the number of scans are stored, no identifier, no cards and no other information about you. After 7 days the counter is reset. The app stores this value in the protected storage of the operating system on your device, in the Keychain on iOS and in the Block Store of Google Play services on Android. It may persist even after the app is deleted. It only serves to enforce the free quota and is not transmitted to us.

### Retrieval of card, price and exchange-rate data

The app downloads these data directly from the providers listed below. In doing so, the providers necessarily receive your IP address, the time, the requested file and possibly the device type and operating system for technical reasons. We do not send any scan or collection data. Some providers deliver their data via content delivery networks such as Cloudflare, so your request may pass through servers in various countries. The providers process this information under their own responsibility in accordance with their own privacy policies.

| Provider | Purpose | Operator / location |
| --- | --- | --- |
| [YGOPRODeck](https://ygoprodeck.com/privacy-policy/) | Yu-Gi-Oh! card data, US prices (TCGplayer) | Operator does not state its registered office, processing possible worldwide, see section 4 |
| Cardmarket | Public Price Guide (Yu-Gi-Oh! and Pokémon) | Sammelkartenmarkt GmbH & Co. KG, Berlin, Germany |
| [Frankfurter](https://frankfurter.dev/) | Exchange rates of the European Central Bank | Open-source project, delivered via Cloudflare. According to the provider, it collects no personal data. |

The Pokémon card catalogue comes from [TCGdex](https://www.tcgdex.net/privacy-policy) (MIT licence) and is included in the app. The app does not connect to TCGdex for this.

If you tap a link in the app, for example "View on Cardmarket" on a card, subscription management or sortup.ch, the page opens in your browser or in the store app. In the case of Cardmarket, the app passes on the card name as a search term. From then on, the privacy policy of the respective provider applies.

### Notice about new versions

So that the app can let you know about an update, from version 3.0.11 it retrieves a small file with the latest version number from sortup.ch at most once a day. In doing so, GitHub, as the host of our website, necessarily receives your IP address, the time and the requested file for technical reasons (see "Website sortup.ch"). We do not send an identifier, your app version or any information about your collection.

### Text recognition with Google ML Kit

For text recognition, the app uses Google's ML Kit. Recognition runs on the device; camera images and recognised text are not sent to Google. However, ML Kit sends technical diagnostic and usage data to Google: device manufacturer, model, operating system version and build, app name and app version, performance metrics such as processing time, the technical configuration (e.g. image format and resolution), events and error codes, and a per-installation identifier. According to Google, this identifier is not intended to uniquely identify you or your device. Google transmits the data encrypted, uses them to diagnose and analyse ML Kit and, according to Google, does not pass them on to third parties. We are not aware of any setting to switch off this transmission in ML Kit.

### Purchases and subscriptions

Purchases are made via Google Play or the App Store. Google and Apple process your account and payment data under their own responsibility. The app queries your subscription status directly from the store and stores it locally (valid for up to 7 days without internet). Through the developer consoles we receive information about purchases, such as order number, product, time, country, amount and status, but no payment data. We use this information to manage purchases and subscriptions, to answer enquiries about them and to keep our accounts.

If you redeem a promo code in the app on Android, the app checks it on your device. From version 3.0.11, for this and any later subscription purchase, it also sends the code and a random number for this installation to Google Play. The number contains no information about you. If you have never redeemed a promo code, the app sends none of this. On the iPhone, the app opens the App Store with your code, or you enter it in Apple's redemption window. Apple then tells us the corresponding offer. You take out the free week in the store, to which this section also applies.

### Evaluation of subscriptions

Google and Apple notify us when something changes about a subscription: start, renewal, cancellation, end or refund. Cloud functions process these notifications, retrieve the details from Google Play and store the following information in a database at Google Cloud in Zurich (Switzerland). This applies to all subscriptions, including those without a promo code.

- **Per subscription:** promo code (if redeemed), platform, country, tier, term, the store's subscription identifier, on Android the order number and the random number, start, redemption date, status and end date
- **Per payment:** the store's order number, date, amount, currency, payout to us (estimated by us for Apple) and any refund

Your name, your e-mail address and your payment data are not stored there. If you already had your subscription before this evaluation was introduced, the earlier payments are also added on Android.

We use this information to see how subscriptions develop (for example by offer and country), how many come from a promo code and how long they run compared with others. We also use it to settle accounts with partners who pass on a code and may receive remuneration for it. Partners only receive totals per code from us, never information about individual purchases. Operation and maintenance are handled by the same IT service provider as for feedback, also as a processor. If you do not want your subscription to be linked to a promo code, take it out without a code.

### Usage statistics

So that we can see what works well in SortUp and what does not, the app uses Google Analytics for Firebase. Before that, we show you a notice: at the first start or, if you already had SortUp, once after the update. Nothing is recorded until you tap "Got it" there. You can switch the statistics off right there or later in the settings under "Usage statistics". The app works exactly the same without them.

We record these events:

- Introduction completed
- Session started and ended, with number of scans, duration and share of unrecognised cards
- Free limit reached, subscription page viewed, purchase started and purchase completed
- Promo code redeemed, export used, Japanese mode switched on or off

In addition, there is information that Firebase records automatically:

- app starts, screens viewed, time of use and updates, on Android also the deletion of the app or its data
- for purchases, the product, the price and the currency
- on Android, the source of the installation, for example "instagram", if you came to Google Play via a tagged link
- a random identifier of the app installation, device model, operating system, app version, language and an approximate location that Google derives from your IP address

We do not use your device's advertising ID. Cards, images, the value of your collection and your name are never recorded. We only use the information to improve SortUp, not for advertising. Google processes it on our behalf.

### Crash reports

If the app crashes or an error occurs, it sends an error report to Google via Firebase Crashlytics. The report contains the place in the program where the error occurred, the state of the app, device model, operating system, app version, information about memory and storage space, the type of internet connection and random identifiers of the installation. So that we can put the frequency of crashes into perspective, Firebase also reports when the app was opened. Cards and images are not included. Google processes the reports on our behalf. If you switch off the usage statistics, the app no longer sends any crash reports either.

### Feedback

After a scan round of 5 or more cards, you can voluntarily give us feedback. The app only sends your star rating (1–5) and your text (at most 300 characters) to a cloud function at Google Cloud in Zurich (Switzerland). App version, device, operating system and subscription tier are not sent. The function forwards the feedback via our e-mail service Hostpoint to support@sortup.ch and does not store it itself. For technical reasons, Google Cloud sees your IP address and deletes the access logs after at most 30 days. Operation and maintenance of the cloud functions are handled by an IT service provider in Switzerland commissioned by us as a processor. It may only process the data on our behalf.

If direct sending does not work, for example without an internet connection, your mail app opens with a prepared message. This also contains the app version, operating system (iOS or Android) and subscription tier. You see what it contains before sending. Because the message comes from your own mailbox, we then also receive your e-mail address. We use the feedback to improve the app and, where appropriate, to reply to you.

If you give 4 or 5 stars, the app offers to let you rate SortUp in the App Store or on Google Play. This rating is handled entirely by Apple or Google; we receive no data from you.

### Contact by e-mail

If you write to us, we process your e-mail address and the content of your message in order to respond to your request. Our e-mail service is Hostpoint AG in Switzerland.

### Backups, backup file and sharing

Depending on your device settings, your collection (the sessions with the scanned cards), your settings and, on Android, the information about the redeemed promo code are included in the device backup of your Google or Apple account. The downloaded card and price data are excluded because the app can reload them at any time. We have no access to these backups. However, a device backup does not always bring your sessions back:

- **iPhone:** If you delete the app and reinstall it from the App Store, your sessions are gone, even with an iCloud backup. The backup only takes effect if you restore an entire iPhone, for example when switching to a new device.
- **Android:** If you reinstall SortUp from the Play Store, your sessions only come back if Google backup is active. It runs about once a day, so changes from the last few hours may be missing. If you install the app from a downloaded file (APK), the sessions are gone.
- **Both:** If you reset your phone or switch to a new one without a backup, your sessions are gone.

Only a backup file protects you against all of these cases. With Pro you can create one under Settings › Backup. It contains your sessions and templates, is only created if you trigger it yourself, and is stored wherever you save it. We do not receive it. Where you store the file and who you share it with is up to you. You can restore a backup file even without a subscription. In the event of slight negligence, we are not liable for lost sessions (sections 11 and 12 of the [terms](agb.html#deine-verantwortung)).

You only share the export as text or CSV and the scan log if you trigger this yourself. The privacy policy of the target app you choose applies.

### Website sortup.ch

The website is hosted on GitHub Pages (GitHub, Inc., USA, a Microsoft company). Hostpoint AG (Switzerland) only provides the domain and e-mail. On every visit, GitHub stores your IP address for security purposes, even if you do not have a GitHub account. GitHub determines how long, see the [GitHub Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). We have no access to these logs. The website sets no cookies and does not load any fonts, images or scripts from third parties.

We count how often our website is visited (home page and guide), where the visits come from (for example Instagram, Google or a QR code at a trade fair) and how often someone taps the link to the App Store or Google Play. For this, your browser sends this information to a cloud function at Google Cloud in Zurich. Only totals per day are stored, without IP address, without identifier and without information about your device. For technical reasons, Google Cloud sees your IP address and information about your browser and deletes the access logs after at most 30 days. If you have switched on "Do Not Track" or "Global Privacy Control" in your browser, we do not count your visit.

If you tap a store link or, in Safari, the App Store banner, we tell Apple or Google which source you came from, for example "instagram". Apple and Google show us aggregated figures on this, such as how often the app was then downloaded.

### Waiting list

Before the launch you could sign up for a waiting list on sortup.ch. Since SortUp became available in the App Store and on Google Play, the form no longer exists and we accept no new entries. If you signed up, your e-mail address and, if provided, your phone type (iPhone or Android) are in our mailbox support@sortup.ch at Hostpoint. The information was transmitted via a cloud function at Google Cloud in Zurich, which stored nothing itself. The same applies to its access logs as for feedback. We only use your information to inform you about the launch of SortUp and to send you the right store link. Each of these e-mails explains how to unsubscribe. You can unsubscribe at any time by e-mail to <support@sortup.ch>. We delete the waiting list no later than 26 March 2027, 3 months after the launch of SortUp.

## 4. Disclosure abroad

Some of the recipients mentioned are located outside Switzerland:

- **Switzerland:** The cloud functions for feedback, subscription notifications and the website visit counter, as well as the database with the subscription information and the visit figures, are located in the Google Cloud region Zurich. E-mail and domain are with Hostpoint in Switzerland.
- **EU/EEA (Germany for Cardmarket):** According to Annex 1 of the Data Protection Ordinance (DPO), these countries provide an adequate level of data protection.
- **USA:** Google (Google Play, ML Kit, Google Cloud, Firebase) and GitHub (website) are based in the USA. US companies certified under the Swiss-U.S. Data Privacy Framework are considered adequately protected. According to their own statements, Google LLC and GitHub, Inc. are certified under it. We base the disclosure to Google and GitHub on this.
- **Other countries at Google:** Google may also process usage statistics, crash reports and certain data of the cloud services, such as logs and subscription notifications on their way to the database, in other countries where it operates data centres. For countries without adequate data protection, we rely on the standard data protection clauses in Google's contracts (Art. 16 para. 2 let. d FADP).
- **Worldwide:** YGOPRODeck states neither its operator nor its server location, and data sources may deliver their data via content delivery networks (e.g. Cloudflare). Your request may therefore be processed in any country in the world, including countries without adequate data protection. Only the technical information of the request is affected, such as your IP address, not any scan or collection data. We base this disclosure on Art. 17 para. 1 let. b no. 1 FADP: it is directly connected with the performance of the user agreement with you, because without these requests the app cannot load any card, price and exchange-rate data.

## 5. How long data are stored

- Data in the app: until you delete them or uninstall the app. You delete copies in your device backup in your device's backup settings.
- Free scan counter: reset every 7 days and may persist in the operating system's storage even after the app is deleted.
- Backup files: stay with you until you delete them yourself.
- E-mails and feedback: until your request has been dealt with, thereafter at most 24 months.
- Waiting list (including the forwarded e-mails): until you unsubscribe, at the latest until 26 March 2027.
- Logs of the cloud functions (with IP address): at most 30 days.
- Website server logs: determined by GitHub.
- Subscription information in our database: 12 months after the end of the subscription. It is then deleted automatically in the next weekly run. If we delete it earlier at your request, we only keep a check value of the identifiers so that it is not created again. We delete this check value 14 months after the store's last notification about your subscription.
- Monthly totals per promo code for accounting with partners, without information about individual subscriptions: 10 years.
- Website visit figures: only totals per day without information about individual persons, no fixed period.
- Usage statistics: individual data 14 months. Aggregated evaluations without an identifier may be kept longer.
- Crash reports: 90 days.
- Random identifier of the installation at Firebase: until we trigger its deletion, for example when you switch off the usage statistics. Google then removes it within 180 days.
- Purchase information: what is needed for accounting, 10 years from the end of the financial year (statutory retention obligation, Art. 958f Swiss Code of Obligations). Other information as soon as it is no longer needed to manage the subscription.
- For the other third-party providers, their own retention periods apply.

## 6. Data security

The app, website and cloud functions only transmit data in encrypted form (HTTPS). Local data are stored in the protected app storage of your device. Since there are no accounts, we process as little personal data as possible. For the data we do process, we take appropriate technical and organisational protective measures. Neither the app nor the website can read the subscription information in our database. However, there is no absolute security in data transmission and storage.

## 7. No automated individual decisions

SortUp does not make any automated individual decisions within the meaning of Art. 21 FADP. The price estimate is a tool and not a decision about you.

## 8. Your rights

You have the rights under the Swiss Federal Act on Data Protection. These include in particular access to your data (Art. 25 FADP) and, where provided by law, their release or transfer (Art. 28 FADP), rectification and erasure. You can also expressly object to processing (Art. 30 para. 2 let. b FADP). To do so, write to <support@sortup.ch>. We may ask for proof of identity. If your request concerns the subscription information in our database, please give us the order number from the store's purchase confirmation. Without it, we generally cannot find your subscription because we do not store a name with it. If you no longer have it, write to us anyway. You switch off the usage statistics and the crash reports yourself in the settings. Information already recorded remains stored until the end of the period stated in section 5. We generally cannot link it to a person because we have no name for it. We do not know the data on your device, in your backups and in your backup files. You delete these yourself. You can always assert your rights for the processing we are responsible for with us. For processing that Google, Apple, GitHub or the data sources carry out under their own responsibility, you can also contact these providers directly.

You can also file a report with the Federal Data Protection and Information Commissioner (FDPIC, Feldeggweg 1, 3003 Bern, [www.edoeb.admin.ch](https://www.edoeb.admin.ch)).

## 9. Age

SortUp is intended for people aged 16 and over and is not intended for younger people.

## 10. Changes

We update this privacy policy when the app or the law changes, and in any case before we introduce advertising or new third-party services. In the event of material changes, we will also inform you in the app or in the release notes in the store. The version published on sortup.ch applies.
