# CNN and Fox News weekday schedules

[Download the calendar](https://raw.githubusercontent.com/notnews/tv_news_calendar/main/expected.csv) · [Inspect the 35 schedule rules](rules.csv)

What program would you expect to find on CNN or Fox News at a given hour? This calendar gives the regular weekday lineup from February 1, 2022 through March 15, 2025, from 3 p.m. to midnight Eastern. It includes holidays and hours when the expected title is unknown.

Each of the 814 weekdays contributes nine hours for each network, giving 14,652 rows. A program that occupies two hours appears twice. A row represents a scheduled hour. Establishing what actually aired requires separate evidence.

## An example

[CNN temporarily expanded The Situation Room](https://cnnpressroom.blogs.cnn.com/2022/09/22/cnn-announces-new-programming-lineup-through-midterm-elections/) for the 2022 midterms. The calendar returns to [the regular lineup](https://cnnpressroom.blogs.cnn.com/2021/01/11/cnn-announces-new-washington-based-anchor-roles/) after the announced period.

| Eastern date | Start | Expected CNN program |
|---|---|---|
| Friday, November 11, 2022 | 5 p.m. | The Situation Room With Wolf Blitzer |
| Monday, November 14, 2022 | 5 p.m. | The Lead With Jake Tapper |

## Using the calendar

Use `network` and `utc` together as the unique key. Retain all rows when joining other sources. For events spanning multiple hours, match the time intervals they overlap. The end of each interval is one hour after its start and belongs to the next interval.

| Column | Meaning |
|---|---|
| network | `cnnw` for CNN and `foxnewsw` for Fox News |
| utc | Start in UTC, including the date |
| eastern | The same instant in New York time, with the applicable UTC offset |
| expected | Regular program title, blank when no rule applies |
| basis | Origin of the schedule assignment, described below |
| source | Supporting URL, blank when no rule applies |

## Sources and limits

The December 23, 2026 snapshot draws on [Fox program periods](https://github.com/notnews/fox_news_transcripts/blob/main/data/program_periods.csv), the [CNN calendar project](https://github.com/notnews/cnn_transcripts), network announcements and trade reporting. Each rule applies on weekdays between its inclusive start and end dates, at the specified Eastern hour. Dates are clipped to the study window.

- **documented** and **proxy** retain the Fox project's distinction between a documented schedule and a timing assumption based on historical examples.
- **pilot** identifies rules inherited from the CNN evening calendar. **regular** identifies added schedule rules.
- **unknown** means no rule assigns a title. This leaves 349 CNN hours at 9 p.m. before the July 2023 launch of The Source and ten hours at 10 or 11 p.m. during the October 2023 transition.

A citation can establish a time slot without establishing every date in the range. We assumed continuity after the Fox source calendar ended on August 20, 2024 and after the CNN pilot ended on December 31, 2024, except where a later rule supersedes it. The end of the CNN Tonight run is approximate. Special events, substitutions and limited series such as [King Charles](https://cnnpressroom.blogs.cnn.com/2023/11/20/cnn-announces-premiere-date-for-new-primetime-series-king-charles/) can displace the regular lineup.

For comparisons limited to the original calendars, filter on the Eastern date as well as `basis`. After August 20, 2024, the Fox schedule carries forward 888 `documented` hours and 257 `proxy` hours. After December 31, 2024, CNN carries forward 106 `pilot` hours.

## Rebuild

Use Python 3.9 or later with the America/New_York time zone available. The only data input is `rules.csv`. No downloads or credentials are needed.

```sh
python3 schedule.py
python3 -m unittest
```

To revise a period, edit its rule and supporting URL, then rebuild. Overlapping assignments for the same weekday hour raise an error. Unassigned hours stay in the calendar.
