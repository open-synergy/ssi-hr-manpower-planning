# Edit Job Position

> **Module:** `ssi_hr_manpower_planning_ratio`\
> **Extends:** ssi_hr — model `hr.job`, aksi `02-edit`

## Additional Fields

- Anchor: after Flow step 3 (**Edit** button) of the base instruction, the fields below
  can be changed in step 4.
  - On the **Manpower Ratio** tab, **Manpower Ratio**: Enter the number of drivers per
    one person of the job position. Zero means the position does not use the **Ratio**
    method. It cannot be negative.
  - On the **Manpower Ratio** tab, **Manpower Ratio Scope**: Select **Company**,
    **Planning Department** (the department of the planning and its child departments),
    or **Selected Job Positions**.
  - On the **Manpower Ratio** tab, **Manpower Ratio Job Positions**: Shown when the
    scope is **Selected Job Positions**. Select the job positions whose active employees
    are counted.
