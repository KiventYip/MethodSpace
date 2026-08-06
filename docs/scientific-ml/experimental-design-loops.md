---
title: Simulation–experiment closed loop
tags: [scientific-ml, experiment]
---

# Simulation–experiment closed loop

The loop is **hypothesis → measurable prediction → experiment → model or prior update**. Active learning variants reuse the same contract: every iteration must expose a quantity you can falsify with data.

## Protocol obligations

Log protocols, random seeds, dataset versions, and code revisions. Without that trace, you cannot reproduce claims or attribute regressions.

## See also

- [Validation and closed-loop evidence](../validation/index.md)  
- [Data scale and labeling](../engineering-constraints/data-scale-and-labeling.md)  
- [Small-scientific-data overfitting](../problem-space/small-data-learning/failure-regions.md#small-scientific-overfitting)  
- [examples/](https://github.com/KiventYip/MethodSpace/tree/main/examples)
