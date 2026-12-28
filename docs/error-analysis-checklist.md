# Error analysis checklist

Use this checklist before changing features, thresholds, or training data.

1. Separate false positives from false negatives; they have different costs.
2. Check whether errors share signals such as URLs, phone-like numbers, digits, or heavy capitalisation.
3. Confirm the label is actually correct before treating a prediction as an error.
4. Remove personal details from any example copied into issues or docs.
5. Note whether an example is real, synthetic, or adapted, so readers do not mistake demo text for collected data.
6. Re-run the same evaluation setup after a change and compare precision and recall for the spam class.

A single impressive example is not evidence that a change helped.
