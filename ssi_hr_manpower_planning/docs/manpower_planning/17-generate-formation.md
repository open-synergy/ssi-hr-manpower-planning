# Generate Formation - Manpower Planning

> **Module:** `ssi_hr_manpower_planning`\
> **Model:** `manpower_planning`\
> **Menu:** Human Resource > Manpower Planning > Manpower Plannings\
> **Actor:** user in group _Manpower Planning: User_\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Record:** **Department** is filled.
- **Data:** The job positions of the company exist. A job position without any employee
  is still listed.
- **Data:** The employees of the department that fill the job positions exist, are
  active, and have the job position as their main or additional job position.
- **Access:** user in group _Manpower Planning: User_.

## Flow

1. Open the **Human Resource > Manpower Planning > Manpower Plannings** menu.
2. Open the draft planning to fill.
3. Click the **Generate Formation** button. A dialog opens.
4. Fill in the dialog:
   - **Job Positions**: Select the job positions to generate. Leave empty to generate
     all job positions of the company.
   - **Vacancy Basis** _(required)_: Select **Main + Additional** (default) or **Main
     Only**. New lines get this basis.
5. Click **Generate Formation** in the dialog.
6. Open the **Formations** tab to check the lines.
7. For each line, enter the **Target** and change the **Vacancy Basis** if needed.
8. Click **Save**.

## Post-Condition

- The **Formations** tab has one line for each selected job position, or for every job
  position of the company when none is selected. A new line has a **Target** of 0.
- Each line shows **Filled (Main)**, the active employees of the planning company and
  department (including its sub-departments) that have the job position as their main
  job position, and **Filled (Additional)**, the ones that have it as an additional job
  position.
- **Shortage (Main + Additional)** and **Shortage (Main Only)** are the **Target** minus
  the matching filled numbers. **Quantity Vacant** follows the **Vacancy Basis** of the
  line and is negative when there are more people than the **Target**.
- Clicking the button again does not add a second line for a job position and does not
  change the **Target** or **Vacancy Basis**; only the filled numbers are refreshed.
- The filled numbers are a snapshot: later changes of the job position of an employee do
  not change the lines.
- The button is only available in **Draft** status.
