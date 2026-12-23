# Methodology

60 pseudonymous devices report integer event counts once an hour for 30 days. Poisson activity follows work hours and weekend cycles. Scheduled maintenance and randomly injected dips or bursts sometimes look similar. No real identifiers or network access are involved.

For each device and hour of day, shift counts back before averaging up to seven prior days. Require three available observations. Eligible rows before day 10 fit the detector; days 10–29 are evaluated. Maintenance and unusual labels are reserved for interpretation and scoring.

Fit an Isolation Forest on count, historical expectation, signed deviation and calendar features. Compare against absolute historical deviation. Convert both to training-score percentiles, apply the sensitivity cutoff and review up to the daily budget per method. Break score ties by timestamp and device.

Precision is true unusual alerts / reviewed rows; recall is true unusual alerts / all unusual evaluation rows. False positives per device-day use distinct evaluated device-days. No-alert precision is undefined. Both methods share evaluated rows, cutoff rules and daily budget.

A larger queue may recover more unusual hours while also consuming review time on ordinary maintenance. Review precision alongside recall and false positives per device-day.

These are end-of-day rankings on synthetic aggregate counts. Maintenance can mimic unusual activity, and percentile ties can make queue order sensitive to the documented tie-break rule.
