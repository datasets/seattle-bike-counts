Seattle's Fremont Bridge carried 1.2 million bike crossings in 2019, about 3,250 a day. Two years later it was 716,000. A counter in the bridge's two sidewalks has logged crossings by the hour since 2 October 2012. This dataset has every hour up to November 2026, apart from about 150 with no count.

## What stands out

- **The commute shrank; middays and weekends did not.** In 2024 the 8am hour on a weekday averaged 320 crossings, down 40% from 539 in 2019. The 5pm hour was down by a third. The middle of the day was slightly busier than in 2019, and weekend days were level, at about 1,800 crossings.
- **The morning rush was coming back in 2025.** From January to May the 8am hour averaged 343, against 294 a year earlier and 458 in the same months of 2019.
- **2026 is running 5% ahead of the same months of 2019, on a new counter.** January to November came to 1.18 million. The new counter may explain that lead: see below.
- **Summer is more than twice as busy as winter.** From 2013 to 2024, June to August averaged 3,500 crossings a day and December to February 1,600.

## Data

- `hourly.csv`: every hour since 2 October 2012, Seattle time, with the reason for any blank.
- `daily.csv`, `monthly.csv`, `annual.csv`: totals, hours or days counted, and which counter was in use.
- `hour-of-day.csv`: average crossings for each hour, by year, for weekdays and weekends.

## Caveats

- **2026 may be overcounted.** Since mid-January one sidewalk has logged about 15 crossings an hour on average between 2am and 5am. In 2024 neither sidewalk averaged more than 3. If the extra runs all day it adds up to nearly 100,000 crossings, more than the 57,000 lead over 2019. The city has not explained it, and real night riding is possible too.
- **Three counters.** The original stopped on 28 June 2025, [Seattle Bike Blog reported](https://www.seattlebikeblog.com/2025/07/03/sdot-is-replacing-the-13-year-old-fremont-bridge-bike-counter/), and temporary ones followed. The new one appears in the data from 16 January 2026; that date is our reading of the numbers, and the blog says it was installed in 2025.
- **About 11 weeks look estimated.** Late June to 18 July 2025 was blank at first and filled in later: 2 and 9 July are identical, hour by hour. From about 20 November 2025 to 15 January 2026 the counts follow a pattern too regular for a real count.
- **Outage.** The source shows zeros from 13 November to midday on 18 November 2026. They are blank here, so November 2026 is too low. The city may fill them in later.
- **Crossings, not people.** A round trip counts twice, and one bridge is not the whole city.
- **Scooters.** The city renamed this a "bicycle and scooter" counter in mid-2026. It does not say since when scooters are included, or how many there are.
- **Use the total, not the sidewalks.** The city has labelled the two sidewalk columns both ways round, and the split jumps in 2015 and 2025.

## Source and licence

City of Seattle, Department of Transportation, [Fremont Bridge - Combined Bicycle and Scooter Counter](https://data.seattle.gov/Transportation/Fremont-Bridge-Bicycle-Counter/65db-xm6k). The city marks the data Public Domain, and its [terms](https://data.seattle.gov/stories/s/Data-Policy/6ukr-wvup/) ask for no attribution. Totals and averages are calculated by DataHub.

## Upkeep

Updated monthly. The city adds each month's counts some weeks after it ends.
