# Calculate Formation Target - Manpower Planning

> **Module:** `ssi_hr_manpower_planning_ratio`\
> **Extends:** ssi_hr_manpower_planning — model `manpower_planning`, aksi `18-calculate-quantity`

## Modified Flow

- Anchor: Flow step 3 (**Calculate** button) of the base instruction. For every line
  whose **Calculation Method** is **Ratio**, **Driver Quantity** is filled with the
  number of active employees in the **Ratio Scope** (only the main job position counts
  for **Selected Job Positions**), and **Target** is filled with **Driver Quantity**
  divided by **Ratio**, rounded up.
