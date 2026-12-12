# Decisions for Team and Supervisor Confirmation

The following are proposed working decisions, not claimed approvals.

## Proposed package and API

- Package name: `statsteps`.
- Import public methods directly from `statsteps`.
- Return a `CalculationResult` containing a `values` dictionary and `steps`.
- Represent each step as `title`, `explanation`, `formula`, `substitution`,
  and `result`.
- Keep NumPy/SciPy formulas explicit and use SciPy for t distributions only.

## Proposed statistical rules

- Quartiles: R type 7 linear interpolation.
- Sample variance/covariance: denominator `n-1`.
- t interval/test: two-sided interval and exact one-sample Student t tail.
- Minimum n: 2 for variance-based methods.
- Degenerate constant samples: raise a clear error for t-test/correlation/
  regression where division is undefined.
- Pearson correlation: reject zero variance in either variable.
- Linear regression: least squares through an intercept.

## Proposed license and contribution

- License: MIT, proposed as a permissive open-source work license.
- Team and supervisor confirmation is still required before publication.
- No GitHub repository or collaborator role has been changed.

## Items for the team/supervisor

1. Confirm package name and public API.
2. Confirm R type 7 quartiles and n-1 conventions.
3. Confirm whether additional rounding or locale formatting is needed.
4. Confirm the proposed MIT license.
5. Confirm names, group, institution, and instructor fields in report fields.
