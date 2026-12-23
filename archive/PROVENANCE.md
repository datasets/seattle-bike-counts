# Provenance

- **Counts**: https://data.seattle.gov/resource/65db-xm6k.csv?$limit=500000&$order=date, retrieved 23 December 2026, 5,079,808 bytes, sha256 (unzipped) `204e7e475ba8b10cf842387075b433bea6305dbfec922d47511e38f4bcd78633`. Kept here as `fremont-bridge-2026-12-23.csv.gz`. The portal gives the file's last update as 11 December 2026 and its refresh frequency as monthly.
- **Licence**: the dataset record (https://data.seattle.gov/api/views/65db-xm6k.json) says `"licenseId": "PUBLIC_DOMAIN"`, "Public Domain".
- **Portal terms** (https://data.seattle.gov/stories/s/Data-Policy/6ukr-wvup/, the "Terms of Use" link in the portal's footer, read 23 December 2026): "Unless otherwise indicated, data on this site does not require specific attribution." The one limit on use covers lists of individuals, which this is not. The city gives no warranty of completeness or accuracy.
- **robots.txt** (https://data.seattle.gov/robots.txt): `/resource/` is not barred; crawl delay 1 second. The build makes one request.

## What the build relies on, and how it was tested

- **Counter dates.** Seattle Bike Blog (https://www.seattlebikeblog.com/2025/07/03/sdot-is-replacing-the-13-year-old-fremont-bridge-bike-counter/) reports the original counter logged its last bike early on 28 June 2025 and that temporary counters followed. The city's dataset page says nothing about it. The start of the new counter, 16 January 2026, is DataHub's reading of the data: from about 20 November 2025 to 15 January each sidewalk's share of the total follows a near-fixed pattern by weekday and hour, and from 16 January it varies like a real count.
- **Overnight counts.** Hours 2, 3 and 4: from 17 January to 30 November 2026 `sb_count` averages 15.3 an hour and is never below an average of 3 on any night with data; in 2024 the two columns averaged 2.4 and 1.6. If the extra 13 an hour ran through all 7,498 hours counted, it would come to about 97,000 crossings. January to November 2026 is 1,182,759; January to November 2019 is 1,125,769, a gap of 56,990.
- **Outage.** 133 hours in a row of zeros from 00:00 on 13 November 2026. The next longest run of zero totals is 12 hours, in February 2019.
- **Sidewalk names.** The city's own export of December 2024 (Internet Archive, 29 December 2024) labels the `nb` figures as the east sidewalk; the page in December 2026 labels the same figures west. Hourly totals to November 2024 are identical in both files.
- **Scooters.** The page was called "Fremont Bridge Bicycle Counter" on 21 May 2026 and had its present name by 15 August 2026 (Internet Archive). The description still mentions only bicycles.
