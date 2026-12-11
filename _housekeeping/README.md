# Weekly housekeeping reports

One report per ISO week, `YYYY-Www.md`, written by the Sunday-evening
housekeeping run. It reviews the past seven days of both publications (day
files, audit logs, source sweeps, pressure inputs) against DESIGN.md and the
task prompts, lists findings and recommendations, and records any change it
made itself. The only change it may make on its own is to the `search` and
`fetch` fields of `_data/sources.yml`, for sources that failed on three or
more mornings, after testing the new query. Everything else is a
recommendation for the owner.

This folder starts with an underscore, so Jekyll does not publish it on the
site; the reports are public on GitHub.
