---
layout: project
title: MAE 3270 - Materials
description: Class Project
technologies: N/A
---

# Torque Wrench Design and Analysis

![Torque wrench render](../../assets/images/[TODO-hero-image].jpg)

*Cornell University · MAE 3270 · Fall 2026*

**Chris Gargan** · [TODO: Worked independently OR worked with NAME]

## Project Overview

For this project, I designed a non-ratcheting, horizontally indicating torque wrench with a 3/8-inch square drive and a rated torque of 600 in-lbf.

The primary design objective was to maximize handle deflection at the rated torque while satisfying a minimum load-point deflection of 1.00 inch. The design also had to satisfy the following safety requirements:

- Static failure safety factor: **2.0**
- Crack-growth safety factor: **2.0**, assuming an initial crack depth of 0.040 inches.
- Fatigue safety factor: **1.5**, for 100,000 fully reversed cycles (T = ±600 in-lbf).

[TODO: Summarize your final design, including the selected material, handle geometry, and achieved deflection.]

---

## 1. The Baseline Design

### 1.1 Results

#### Hand Calculations

The baseline design used M42 steel with a Young's modulus of 32.0 million psi. The handle was modeled as a rectangular cantilever beam with the following dimensions:

- Lever arm: 16.0 inches
- Handle width (h): 0.450 inches
- Handle thickness (b): 0.500 inches

The hand calculations were performed using elementary beam theory.

**Applied Force**

\[
F = \frac{T}{L} = \frac{600}{16} = 37.50 \text{ lbf}
\]

**Area Moment of Inertia**

\[
I = \frac{bh^3}{12}
= \frac{0.500(0.450)^3}{12}
= 0.003797 \text{ in}^4
\]

**Maximum Normal Stress**

\[
\sigma_{\max} = \frac{Mc}{I}
= \frac{600(0.450/2)}{I}
= 35.56 \text{ ksi}
\]

**Load-Point Deflection**

\[
\delta = \frac{FL^3}{3EI}
= 0.4214 \text{ in}
\]

The baseline design did not meet the minimum 1.00-inch deflection requirement. It also failed the crack-growth requirement, achieving a safety factor of approximately 1.06 compared to the required 2.0.

| Parameter | Baseline Result | Requirement |
|---|---:|---:|
| Load-point deflection | 0.4214 in | ≥ 1.00 in |
| Static safety factor | 10.4 | ≥ 2.00 |
| Crack-growth safety factor | 1.06 | ≥ 2.00 |
| Fatigue safety factor | 4.22 | ≥ 1.50 |

#### FEM Calculations

The baseline FEM model was analyzed in ANSYS Mechanical. A lateral force of 37.50 lbf was applied at the end of the handle, with a fixed boundary condition applied to the upper 0.40 inches of the square drive.

| FEM Result | Value |
|---|---|
| Maximum normal stress anywhere in the model | [TODO] ksi at [TODO: location] |
| Load-point displacement | [TODO] in |

![Baseline FEM stress contour](../../assets/images/[TODO-baseline-fem].png)

*Figure 1. Baseline torque wrench FEM stress contour.*

### 1.2 FEM and Hand Calculation Comparison

#### How do the FEM and hand-calculated maximum normal stresses compare? If they differ significantly, why?

[TODO: State both values and calculate the percentage difference. Explain any differences between the idealized beam model and the FEM model. Consider stress concentrations near the transition between the drive and handle.]

#### How do the FEM and hand-calculated displacements compare? If they differ, why?

[TODO: State both values and calculate the percentage difference. Explain differences between the idealized fixed support used in the hand calculation and the actual clamp location and drive geometry represented in FEM.]

---

## 2. My Design

### 2.1 CAD Model and Geometry

[TODO: Describe your final geometry and explain your design decisions. Discuss whether the handle is rectangular, tapered, or another shape, and how you modified the lever arm, width, and thickness relative to the baseline.]

| CAD Feature | Dimension |
|---|---:|
| Drive centerline to load point (L) | [TODO] in |
| Handle width (h) | [TODO] in |
| Handle thickness (b) | [TODO] in |
| Square drive | 0.375 × 0.375 in |
| Drive protrusion | 0.500 in |
| Clamped portion of drive | Upper 0.400 in |
| [TODO: Additional feature or fillet radius] | [TODO] |

![CAD model with key dimensions - top view](../../assets/images/[TODO-cad-top].png)

![CAD model with key dimensions - side view](../../assets/images/[TODO-cad-side].png)

*Figure 2. Dimensioned CAD model showing the final torque wrench geometry from the top and side views.*

### 2.2 Material Selection and Mechanical Properties

I selected **[TODO: Material name and condition/temper]** using the ANSYS Granta EduPack material database.

[TODO: Explain why you selected this material. Discuss its mechanical strength, fracture toughness, fatigue properties, cost, machinability, recyclability, and corrosion resistance.]

#### Material Properties

| Property | Value Used |
|---|---:|
| Young's modulus | [TODO] psi |
| Poisson's ratio | [TODO] |
| Yield or tensile strength | [TODO] ksi |
| Fracture toughness (K_IC) | [TODO] ksi√in |
| Fatigue strength at 10⁵ cycles, R = −1 | [TODO] ksi |
| Density | [TODO] lb/in³ |

[TODO: Explain which values were selected from the Granta database, including whether you used the midpoint, lower bound, or another value from the provided material ranges.]

#### Hand Calculation Design Checks

| Design Requirement | Result | Requirement |
|---|---:|---:|
| Load-point deflection | [TODO] in | ≥ 1.00 in |
| Static safety factor | [TODO] | ≥ 2.00 |
| Crack-growth safety factor | [TODO] | ≥ 2.00 |
| Fatigue safety factor | [TODO] | ≥ 1.50 |

### 2.3 FEM Model Setup

The final CAD model was imported into ANSYS Mechanical for finite element analysis.

[TODO: Describe your FEM setup. Explain how the upper 0.40 inches of the square drive were fixed and how the lateral force was calculated and applied.]

The applied force was calculated using:

\[
F = \frac{T}{L} = \frac{600}{[L]} = [TODO] \text{ lbf}
\]

This force produces the required rated torque of 600 in-lbf.

![ANSYS model showing the clamped region and applied load](../../assets/images/[TODO-fem-setup].png)

*Figure 3. FEM boundary conditions showing the fixed region (A) and applied load (B).*

### 2.4 FEM Stress Analysis

![ANSYS normal stress contour](../../assets/images/[TODO-fem-contour].png)

*Figure 4. ANSYS normal stress contour under the rated torque of 600 in-lbf. [TODO: Identify the plotted stress component and location of maximum stress.]*

### 2.5 FEM Results

| Quantity | FEM Result |
|---|---:|
| Maximum normal stress anywhere in the model | [TODO] ksi |
| Location of maximum normal stress | [TODO] |
| Load-point deflection | [TODO] in |
| Torque wrench sensitivity | [TODO] in/(in-lbf) |
| Maximum von Mises stress (optional) | [TODO] ksi |

[TODO: Discuss whether your design meets the minimum 1.00-inch deflection requirement. Compare the maximum FEM stress to the material's strength and discuss how the FEM results compare with your hand calculations.]

### 2.6 Weight, Cost, and Material Tradeoffs

| Quantity | Result |
|---|---:|
| Volume (from CAD) | [TODO] in³ |
| Weight | [TODO] lb |
| Material price | [TODO] USD/lb |
| Material cost | [TODO] USD |
| Recyclability | [TODO] |
| Machinability | [TODO] |
| Fresh water corrosion resistance | [TODO] |

[TODO: Summarize the tradeoffs associated with your material selection. Discuss how cost, weight, machinability, recyclability, and corrosion resistance influenced your final design.]

---

## 3. Reflection

This design represents an initial step toward developing a manufacturable and commercially viable torque wrench. Additional considerations would be necessary before bringing the product to market.

### 3.1 What other environmental, economic, safety, or aesthetic factors would I consider before manufacturing and selling the wrench?

[TODO: Discuss additional factors such as manufacturing costs, product durability, user ergonomics, safety, quality control, environmental impact, and appearance.]

### 3.2 What additional information, knowledge, and skills would I need?

[TODO: Discuss the additional engineering knowledge and practical skills needed to fully design, manufacture, test, and sell the torque wrench.]

### 3.3 How would I acquire that knowledge beyond Google and AI?

[TODO: Discuss resources such as engineering textbooks, technical standards, industry professionals, manufacturing experience, laboratory testing, and consultation with subject-matter experts.]

### 3.4 Why is lifelong learning essential for engineers, and how would I approach it?

[TODO: Reflect on the importance of continuous learning as engineering technologies, materials, manufacturing processes, and industry standards evolve. Explain how you would continue developing your engineering knowledge throughout your career.]

---

## 4. Appendix: Hand Calculation Code

The following code was used to perform the analytical calculations and evaluate different combinations of materials and geometries during the design process.

```matlab
% TODO: Paste your MATLAB or Python script here
```

---

## Technologies Used

- Autodesk Fusion – CAD modeling
- ANSYS Mechanical – Finite element analysis
- ANSYS Granta EduPack – Material selection
- MATLAB – Analytical calculations and design iterations

---

[Back to Projects](../)