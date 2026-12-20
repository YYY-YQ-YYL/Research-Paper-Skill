# A short draft for review

**Synthetic exercise.** All values, scenarios and reviewer comments in this example are fictional. This document deliberately includes claims for a reviewer to check.

## Abstract

We solve the problem of missing sensor values. Our classifier improves accuracy by three percentage points over the baseline and prevents equipment failures.

## Methods

We classify sensor windows as normal or faulty. A adds a binary observation mask as an input feature. B computes the mean over observed entries. Without B the mean is taken over the full window after zero filling. The classifier also receives other features. We expect the entire prediction to stay unchanged if missing entries are appended.

## Table 1. Fault classification on simulated windows

The four configurations use the same test windows, classifier family and training schedule. Every window contains at least one reading. The table reports a single run.

| Configuration | Accuracy |
|---|---:|
| Baseline | 72% |
| A only | 73% |
| B only | 74% |
| A and B | 78% |

## Reviewer comment

Please explain whether the improvement can be attributed to the observation mask alone and address the case of a complete sensor outage.
