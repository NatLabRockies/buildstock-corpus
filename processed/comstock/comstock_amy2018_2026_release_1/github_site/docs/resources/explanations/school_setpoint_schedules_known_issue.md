<!-- comstock comstock_amy2018_2026_release_1 | github_site | docs/resources/explanations/school_setpoint_schedules_known_issue.md | status: site_page | source_url: https://github.com/NatLabRockies/ComStock.github.io/blob/13449c66a4a998991212fbe618cdd7860ebd9796/docs/resources/explanations/school_setpoint_schedules_known_issue.md | publication_url: https://natlabrockies.github.io/ComStock.github.io/docs/resources/explanations/school_setpoint_schedules_known_issue.html | corpus_version: comstock_amy2018_2026_release_1-v1 -->
# School HVAC Setpoint Schedules Do Not Follow the School Calendar in ComStock 2026 Release 1

# Issue Report: School HVAC Setpoint Schedules Do Not Follow the School Calendar in ComStock 2026 Release 1

## Summary of Issue
In ComStock primary and secondary school models, the heating and cooling setpoint schedules do not follow the school calendar. School zones are held at occupied setpoints on weekends, on holidays, and through the summer, which likely overstates school heating and cooling energy.

## Status
Impacts primary school and secondary school building models in ComStock 2026 Release 1. This issue will be fixed in a future ComStock dataset release.

## Details
The heating and cooling setpoint schedules in these models have no summer or holiday period, and on weekends they repeat the weekday hours. The other schedules do follow the calendar: occupancy, lighting, and plug load schedules drop in summer (classroom occupancy peaks at 10%) and are mostly zero on weekends and holidays. As a result, HVAC systems condition empty school buildings as though they were occupied. This is unintended.

## Impacts on Energy Results
Heating and cooling energy in primary and secondary schools is likely overstated. Other building types and other end uses are not affected.

## Recommendations
Treat heating and cooling energy for primary and secondary schools as likely overestimates until the issue is fixed, and use the latest ComStock dataset release once it is available.
