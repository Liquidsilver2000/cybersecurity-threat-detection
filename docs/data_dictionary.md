# Data dictionary

`timestamp` represents the start of a synthetic hour. `device` is a fictional ID. `day` and `hour` index the period. `count` is aggregate events per hour. `maintenance` and `unusual` are hidden simulator annotations. `expected` is a past-only reference count; `deviation` is residual divided by square root of expected count (floor 1). `workday`, `hour_sin`, `hour_cos` encode the calendar. `forest_score` and `rolling_score` are training percentiles. `forest_alert` and `rolling_alert` flag queued records.
