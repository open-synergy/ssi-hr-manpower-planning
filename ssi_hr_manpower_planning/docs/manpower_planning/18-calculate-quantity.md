# Calculate Formation Target - Manpower Planning

> **Module:** `ssi_hr_manpower_planning`\
> **Model:** `manpower_planning`\
> **Menu:** Human Resource > Manpower Planning > Manpower Plannings\
> **Actor:** user in group _Manpower Planning: User_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Record:** The **Formations** tab has at least one line.
- **Access:** user in group _Manpower Planning: User_.

## Flow

1. Open the **Human Resource > Manpower Planning > Manpower Plannings** menu.
2. Open the draft planning to calculate.
3. Click the **Calculate** button.
4. Open the **Formations** tab to check the lines.

## Post-Condition

- The **Target** of every line whose **Calculation Method** is not **Manual** is filled
  by that method. Methods other than **Manual** are added by other modules; without them
  no line changes.
- The **Target** of a line whose **Calculation Method** is **Manual** is not changed.
- The **Target** can still be edited by hand while the planning is **Draft**; clicking
  **Calculate** again overwrites the **Target** of the non-manual lines.
- The button is only available in **Draft** status.
