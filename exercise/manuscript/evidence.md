# Numerical evidence and reproducibility

## Wilson action by volume and start

Each entry is the mean normalized plaquette after burn-in. Columns within a size give hot then cold starts. Coupling is the bare Euclidean Wilson parameter.

| N | β | 8 hot | 8 cold | 12 hot | 12 cold | 16 hot | 16 cold |
|---|---|---|---|---|---|---|---|
| 2 | 0.01 | 0.0009 | 0.0027 | 0.0023 | 0.0026 | 0.0030 | 0.0024 |
| 2 | 6 | 0.8643 | 0.8701 | 0.8631 | 0.8697 | 0.8636 | 0.8700 |
| 2 | 24 | 0.9677 | 0.9685 | 0.9677 | 0.9685 | 0.9679 | 0.9685 |
| 3 | 0.01 | 0.0013 | 0.0011 | 0.0009 | 0.0003 | 0.0003 | 0.0009 |
| 3 | 6 | 0.5450 | 0.5973 | 0.5411 | 0.5977 | 0.5408 | 0.5976 |
| 3 | 36 | 0.9423 | 0.9435 | 0.9423 | 0.9435 | 0.9423 | 0.9434 |


![Mean Wilson plaquette on each lattice. Solid lines show hot starts and dashed lines cold starts.](figures/wilson.png)

## Haar spectral edge and pinned fluctuations

Entries count draws at or below the edge out of three. Residuals and all individual eigenvalues are supplied in the data.

| L | N = 2 | N = 3 | N = 6 | N = 10 |
|---|---|---|---|---|
| 4 | 3 | 3 | 3 | 3 |
| 6 | 3 | 2 | 3 | 3 |
| 8 | 3 | 3 | 3 | 2 |
| 10 | 3 | 1 | 3 | 2 |


![Haar-link spectral edge. Bars span the actual draws, with the dashed line at the tree norm.](figures/haar.png)

Each conditional Haar cell has 40 independent fields at fixed blocked products.

| L | SU(2) mean | SU(2) variance | SU(3) mean | SU(3) variance |
|---|---|---|---|---|
| 4 | 0.49957 | 0.08437 | 0.51770 | 0.02221 |
| 6 | -0.03931 | 0.02154 | 0.00873 | 0.00393 |
| 8 | -0.01719 | 0.01546 | -0.00391 | 0.00169 |


## Finite spectral tail

For each slice set the empirical cumulative mass at rank $j$ to $j/(NL^3)$. A least-squares slope for $\log[-\log(j/(NL^3))]$ against $\log \lambda_j$ estimates a descriptive negative exponent over a chosen rank window. Both windows use only the twelve computed modes. Nearly repeated eigenvalues and left censoring make the fits unstable.

The following illustrative rows use the weak-endpoint coupling on the largest volume.

| Start | N | Lowest λ | Ranks 1–6 | Ranks 4–12 |
|---|---|---|---|---|
| cold | 2 | 0.03990 | 0.095 | 0.913 |
| hot | 2 | 0.07145 | 0.219 | 0.244 |
| cold | 3 | 0.07148 | 0.121 | 1.171 |
| hot | 3 | 0.10200 | 0.502 | 0.326 |


## Prime-counting checks

![Signed error of the truncated explicit formula. Each marker is a sampled half-integer.](figures/arithmetic.png)

| x | Sieved ψ | 100 zeros | 1,000 zeros | 10,000 zeros |
|---|---|---|---|---|
| 100.5 | 94.05 | 95.01 | 94.17 | 94.05 |
| 10,000.5 | 10,013.40 | 10,019.49 | 10,018.35 | 10,013.66 |
| 1,000,000.5 | 999,586.60 | 999,638.24 | 999,623.29 | 999,581.51 |
| 99,999,999.5 | 99,998,242.80 | 99,997,381.88 | 99,997,859.56 | 99,998,374.63 |


## Held-out test for the five-prime model

| N | s | Arithmetic target | Gauge fit | Absolute error |
|---|---|---|---|---|
| 2 | 2.6 | 0.736573 | 0.019576 | 0.716997 |
| 2 | 3.0 | 0.877181 | 0.006507 | 0.870674 |
| 2 | 4.0 | 1.177722 | 0.000410 | 1.177312 |
| 3 | 2.6 | 0.736573 | 0.001820 | 0.734753 |
| 3 | 3.0 | 0.877181 | 0.000312 | 0.876869 |
| 3 | 4.0 | 1.177722 | 0.000004 | 1.177718 |


![Fit with H fixed to one. The vertical line separates training values on the left from the held-out values.](figures/prime_fit.png)

## An exact open-box radius

Classify positive or negative directed steps by whether they end at the middle coordinate (in) or an outside coordinate (out). Let $j=0,1,2$ count the middle coordinates perpendicular to the step. Order the types as in(0,1,2), out(0,1,2). From in($j$) there are $2j+1$ out($j$) successors and $2-j$ in($j+1$). From out($j$) there are $2j$ out($j-1$) and $2-j$ in($j$). Omit terms with zero coefficient. With $t=\sqrt{10}$ the resulting six-by-six nonnegative matrix sends $(5t/16,5/4,t/2,5/8,t/4,1)$ to $t$ times itself. Lifting the strictly positive vector to all oriented links proves the spectral radius is $t$ by the row-sum bound after diagonal similarity. The symbolic check in Python uses exact arithmetic.
