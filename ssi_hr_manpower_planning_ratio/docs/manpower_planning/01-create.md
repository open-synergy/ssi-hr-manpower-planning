# Create Manpower Planning

> **Module:** `ssi_hr_manpower_planning_ratio`\
> **Extends:** ssi_hr_manpower_planning — model `manpower_planning`, aksi `01-create`

## Additional Fields

- Anchor: Flow step 4 (**Formations** tab, **Add a line**) of the base instruction, the
  line has the columns below. They are used when **Calculation Method** is **Ratio**.
  - **Ratio**: Enter the number of drivers per one person. It must be greater than zero.
  - **Ratio Scope**: Select **Company**, **Planning Department** (the department of the
    planning and its child departments), or **Selected Job Positions**.
  - **Ratio Job Positions**: Select the job positions counted as drivers. Only used, and
    then required, when the scope is **Selected Job Positions**.
  - **Driver Quantity**: Read-only. Filled by the **Calculate** button.
