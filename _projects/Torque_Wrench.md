
---
layout: project
title: Torque Wrench Design and Analysis
description: Mechanical design, material selection, analytical calculations, and finite element analysis of a 600 in-lbf torque wrench.
technologies: Autodesk Fusion, ANSYS Mechanical, ANSYS Granta EduPack, MATLAB
---

# Torque Wrench Design and Analysis

![Torque wrench CAD model](../../assets/images/torque-wrench-cad.png)

*Cornell University · MAE 3270 · Spring 2026*

**Chris Gargan**

For this project, I designed a non-ratcheting, horizontally indicating torque wrench with a 3/8-inch square drive and a rated torque of 600 in-lbf.

The primary design objective was to maximize handle deflection at the rated torque while satisfying a minimum load-point deflection of 1.00 inch. The design also had to satisfy several mechanical safety requirements:

- Static failure safety factor: **2.0**
- Crack-growth safety factor: **2.0**, assuming an initial crack depth of 0.040 inches.
- Fatigue safety factor: **1.5**, for 100,000 fully reversed cycles (T = ±600 in-lbf).

I selected Aluminum 7075-T6 for my final design because of its relatively low density, high strength-to-weight ratio, machinability, and corrosion resistance. I increased the handle length and cross-sectional dimensions to achieve the required deflection while maintaining the required safety factors.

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

The applied force required to produce the rated torque is:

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
= \frac{600(0.450/2)}{0.003797}
= 35.56 \text{ ksi}
\]

**Load-Point Deflection**

\[
\delta = \frac{FL^3}{3EI}
= 0.421 \text{ in}
\]

The baseline design did not meet the minimum 1.00-inch deflection requirement. It also failed the crack-growth safety requirement.

| Parameter | Baseline Result | Requirement |
|---|---:|---:|
| Load-point deflection | 0.421 in | ≥ 1.00 in |
| Static safety factor | 10.4 | ≥ 2.00 |
| Crack-growth safety factor | 1.06 | ≥ 2.00 |
| Fatigue safety factor | 4.22 | ≥ 1.50 |

#### FEM Calculations

The baseline design was also analyzed using ANSYS Mechanical.

A lateral force of 37.50 lbf was applied at the end of the handle, with a fixed boundary condition applied to the upper 0.40 inches of the square drive.

![Baseline ANSYS boundary conditions](../../assets/images/baseline-fem-setup.png)

*Figure 1. Baseline FEM model showing the fixed support and applied lateral force.*

The finite element analysis produced the following results:

| FEM Result | Value |
|---|---:|
| Maximum normal stress | 71.109 ksi |
| Maximum total deformation | 0.4651 in |

![Baseline ANSYS deformation](../../assets/images/baseline-fem-deformation.png)

*Figure 2. Total deformation of the baseline torque wrench.*

![Baseline ANSYS normal stress](../../assets/images/baseline-fem-stress.png)

*Figure 3. Normal stress distribution in the baseline torque wrench.*

### 1.2 FEM and Hand Calculation Comparison

#### How do the FEM and hand-calculated maximum normal stresses compare?

The hand calculation predicted a maximum normal stress of 35.56 ksi, while the FEM model predicted a maximum of approximately 71.11 ksi.

The FEM maximum is significantly higher because the finite element model accounts for the actual geometry of the wrench, including the transition between the square drive and handle.

This transition creates a stress concentration where the geometry changes abruptly. The hand calculation, on the other hand, treats the handle as a uniform rectangular cantilever beam and does not account for these localized stress concentrations.

Therefore, the hand calculation provides a nominal bending stress, while the FEM model captures the additional localized stresses caused by the geometry.

#### How do the FEM and hand-calculated displacements compare?

The hand calculation predicted a load-point deflection of 0.421 inches, while the FEM model predicted approximately 0.465 inches.

This represents a relatively small difference of approximately 10.5%.

The two results agree more closely because both methods capture the overall bending behavior of the handle. Differences can be attributed to the simplified cantilever assumptions used in the hand calculation compared with the actual drive geometry and fixed boundary conditions represented in ANSYS.

---

## 2. My Design

### 2.1 CAD Model and Geometry

For my final design, I selected a longer and thicker rectangular handle to achieve the required deflection while maintaining sufficient mechanical strength.

The final design uses a 25-inch lever arm and an aluminum 7075-T6 handle with a width of 0.600 inches and a thickness of 0.650 inches.

![Final torque wrench CAD model](../../assets/images/torque-wrench-final-cad.png)

*Figure 4. Final torque wrench CAD model.*

| CAD Feature | Dimension |
|---|---:|
| Drive centerline to load point (L) | 25.000 in |
| Handle width (h) | 0.600 in |
| Handle thickness (b) | 0.650 in |
| Square drive | 0.375 × 0.375 in |
| Drive protrusion | 0.500 in |
| Clamped portion of drive | Upper 0.400 in |

Increasing the lever arm reduces the force necessary to produce the rated torque. The increased handle dimensions also influence the moment of inertia and therefore the overall bending stiffness.

These changes allowed me to achieve the required load-point deflection while maintaining acceptable safety factors for strength, crack growth, and fatigue.

### 2.2 Material Selection and Mechanical Properties

I selected **Aluminum 7075-T6** using the ANSYS Granta EduPack material database.

7075-T6 aluminum offers a useful combination of mechanical strength, low density, and machinability. Compared with the baseline M42 steel, aluminum significantly reduces the weight of the wrench while still providing sufficient strength for the design requirements.

The material properties used in my calculations were:

| Property | Value Used |
|---|---:|
| Young's modulus | 10.5 million psi |
| Poisson's ratio | 0.33 |
| Tensile strength | 72.3 ksi |
| Fracture toughness (K_IC) | 24.2 ksi√in |
| Fatigue strength at 100,000 cycles | 24.4 ksi |
| Density | 0.100 lb/in³ |
| Material cost | $2.57/lb |

The selected material also has several desirable environmental and manufacturing characteristics:

- Recyclability: Yes
- Freshwater corrosion resistance: Excellent
- Machinability: Very easy

I selected the tensile strength and fracture toughness values from the material database for the strength and crack-growth calculations. The fatigue strength was selected for the required 100,000 fully reversed loading cycles.

### 2.3 Hand Calculation Design Checks

The final design was evaluated using the same cantilever beam equations as the baseline design.

**Applied Force**

\[
F = \frac{T}{L}
= \frac{600}{25}
= 24.00 \text{ lbf}
\]

**Area Moment of Inertia**

\[
I = \frac{bh^3}{12}
= \frac{0.650(0.600)^3}{12}
= 0.0117 \text{ in}^4
\]

**Maximum Normal Stress**

\[
\sigma_{\max} = \frac{Mc}{I}
= \frac{600(0.600/2)}{0.0117}
= 15.38 \text{ ksi}
\]

**Load-Point Deflection**

\[
\delta = \frac{FL^3}{3EI}
\]

\[
\delta =
\frac{24(25)^3}
{3(10.5\times10^6)(0.0117)}
= 1.018 \text{ in}
\]

**Crack-Growth Safety Factor**

The stress intensity factor was calculated assuming an initial crack depth of 0.040 inches and a geometric correction factor of 1.12.

\[
K_I = 1.12\sigma_{\max}\sqrt{\pi a}
\]

\[
K_I = 1.12(15,384.6)\sqrt{\pi(0.040)}
\]

\[
K_I \approx 6.11 \text{ ksi}\sqrt{\text{in}}
\]

The crack-growth safety factor is:

\[
n_{\text{crack}} = \frac{K_{IC}}{K_I}
= \frac{24.2}{6.11}
= 3.96
\]

**Static Strength Safety Factor**

\[
n_{\text{strength}} =
\frac{72.3}{15.38}
= 4.70
\]

**Fatigue Safety Factor**

For fully reversed loading, the mean stress is zero and the alternating stress is equal to the maximum bending stress.

\[
n_{\text{fatigue}} =
\frac{24.4}{15.38}
= 1.59
\]

The final hand calculation results are summarized below.

| Design Requirement | Result | Requirement |
|---|---:|---:|
| Load-point deflection | 1.018 in | ≥ 1.00 in |
| Static safety factor | 4.70 | ≥ 2.00 |
| Crack-growth safety factor | 3.96 | ≥ 2.00 |
| Fatigue safety factor | 1.59 | ≥ 1.50 |

The final design satisfies all four requirements. However, the fatigue safety factor is relatively close to the minimum requirement, leaving less margin than the static strength and crack-growth requirements.

### 2.4 FEM Model Setup

The final CAD model was imported into ANSYS Mechanical for finite element analysis.

The upper 0.40 inches of the square drive were constrained, and a lateral force was applied at the end of the handle.

The applied force was calculated from the rated torque and the 25-inch lever arm:

\[
F = \frac{T}{L}
= \frac{600}{25}
= 24.00 \text{ lbf}
\]

This force produces the required rated torque of 600 in-lbf.

![Final ANSYS boundary conditions](../../assets/images/final-fem-setup.png)

*Figure 5. Final FEM boundary conditions showing the fixed support at A and applied force at B.*

### 2.5 FEM Stress and Deformation Analysis

The final design was evaluated in ANSYS using a static structural analysis.

Two primary results were examined: total deformation and normal stress.

#### Total Deformation

![Final ANSYS total deformation](../../assets/images/final-fem-deformation.png)

*Figure 6. Total deformation contour of the final torque wrench.*

The maximum total deformation occurred at the end of the handle, as expected for a cantilever beam with a fixed support.

The maximum deformation reported by ANSYS was approximately **1.2429 inches**.

This exceeds the minimum required deflection of 1.00 inch and is approximately 22% greater than the hand-calculated value of 1.018 inches.

The difference is likely attributable to the geometric details and boundary conditions included in the finite element model, which are simplified in the analytical cantilever model.

#### Normal Stress Distribution

![Final ANSYS normal stress contour](../../assets/images/final-fem-stress.png)

*Figure 7. Normal stress distribution in the final torque wrench.*

The ANSYS normal stress analysis reported a maximum stress of approximately **64.06 ksi** near the transition between the square drive and handle.

This is significantly higher than the hand-calculated nominal bending stress of 15.38 ksi.

However, the maximum FEM stress occurs in a localized region near the drive attachment, where the geometry creates a stress concentration. The analytical beam model does not account for this localized effect.

When examining the nearby nodes in the FEM model, the stress is approximately **14.7 ksi**, which is much closer to the hand-calculated value of 15.38 ksi.

This suggests that the hand calculations provide a reasonable estimate of the nominal bending stress along the handle, while the FEM analysis provides additional information about localized stress concentrations near the drive.

The two methods therefore provide complementary information: beam theory estimates the overall bending behavior, while FEM identifies areas where the actual geometry may produce elevated stresses.

#### FEM Results Summary

| Quantity | FEM Result |
|---|---:|
| Maximum normal stress | 64.063 ksi |
| Approximate nearby nodal stress | 14.716 ksi |
| Maximum total deformation | 1.2429 in |
| Applied force | 24.00 lbf |
| Rated torque | 600 in-lbf |

The nearby nodal stress of approximately 14.7 ksi is within approximately 4.3% of the hand-calculated stress of 15.38 ksi.

Although the localized maximum stress is substantially higher, the agreement between the nearby nodal stress and analytical result indicates that the simplified beam model captures the nominal bending behavior reasonably well.

The localized stress concentration should still be investigated further before manufacturing the final wrench. In particular, the drive-to-handle transition may benefit from geometric modifications such as a larger fillet radius to reduce the concentration.

### 2.6 Weight, Cost, and Material Tradeoffs

The weight and material cost were estimated using the rectangular handle dimensions and the density and price of the selected aluminum.

| Quantity | Final Design Result |
|---|---:|
| Handle volume | 9.75 in³ |
| Weight | 0.98 lb |
| Material price | $2.57/lb |
| Material cost | $2.51 |
| Recyclability | Yes |
| Machinability | Very easy |
| Freshwater corrosion resistance | Excellent |

The material cost was calculated using:

\[
\text{Cost} = \text{Weight}\times\text{Price per pound}
\]

\[
\text{Cost} = 0.975(2.57) = \$2.51
\]

The final aluminum design is considerably lighter and less expensive in raw material cost than the baseline steel design.

Aluminum 7075-T6 also offers excellent machinability and freshwater corrosion resistance, making it an attractive option for manufacturing.

One important tradeoff is that aluminum has a lower elastic modulus than steel. This means it is less stiff and will deform more under the same loading conditions. The increased handle dimensions and lever arm help compensate for this difference.

Overall, the selected material provides a good balance between weight, cost, mechanical performance, and manufacturability.

---

## 3. Reflection

This project provided an opportunity to apply material selection, beam theory, CAD modeling, and finite element analysis to a practical mechanical design problem.

One of the most important aspects of the project was understanding the relationship between material properties and geometry. Selecting a material with sufficient strength was only part of the design process. The dimensions of the handle also had a significant influence on stiffness, stress, weight, and overall performance.

The comparison between hand calculations and FEM also demonstrated the importance of using multiple engineering methods to evaluate a design. While the analytical model provided a useful estimate of the overall bending behavior, the FEM model identified localized stress concentrations that would otherwise have been overlooked.

### 3.1 What other environmental, economic, safety, or aesthetic factors would I consider before manufacturing and selling the wrench?

Before manufacturing and selling the wrench, I would consider several additional factors.

From an ergonomic perspective, I would want to ensure that the handle is comfortable to hold and that the user can easily read the torque indicator. The grip should also provide sufficient friction to prevent slipping during use.

From a manufacturing perspective, I would consider the cost of machining, finishing, and assembling the square drive and handle. Although aluminum 7075-T6 is relatively easy to machine, the manufacturing process would still need to maintain accurate dimensions and tolerances.

Safety and reliability would also be important considerations. I would want to investigate the stress concentrations around the square drive and ensure that the wrench could withstand repeated loading without developing cracks or permanent deformation.

Finally, I would consider the environmental impact of manufacturing, including material waste, energy consumption, and the recyclability of the finished product.

### 3.2 What additional information, knowledge, and skills would I need?

I would need additional knowledge of manufacturing processes, material behavior, and product testing to take this design from an initial engineering model to a finished product.

In particular, I would need to understand the machining tolerances required for the square drive and how manufacturing imperfections could affect the strength of the wrench.

I would also want to develop a better understanding of fatigue testing and fracture mechanics. Although the hand calculations and FEM provide useful predictions, physical testing would be necessary to determine how the wrench behaves under repeated loading.

Additionally, I would need experience designing the torque indicator and calibration mechanism to ensure that the wrench provides accurate and repeatable measurements.

### 3.3 How would I acquire that knowledge beyond Google and AI?

I would acquire this knowledge through a combination of textbooks, technical standards, hands-on manufacturing experience, and discussions with experienced engineers.

I would speak with machinists to better understand the practical limitations of manufacturing the wrench and the importance of tolerances and surface finishes.

I would also consult material specialists and testing engineers to learn more about fatigue, fracture mechanics, and how to properly evaluate the reliability of the design.

Finally, I would build a physical prototype and compare its measured deflection and performance with the analytical and FEM predictions. This would help identify limitations in my models and provide a better understanding of the actual behavior of the wrench.

### 3.4 Why is lifelong learning essential for engineers, and how would I approach it?

Lifelong learning is essential for engineers because materials, manufacturing techniques, and analysis methods are continually improving. An engineer must be willing to learn new methods and adapt their knowledge to solve increasingly complex problems.

This project demonstrated how different engineering tools can complement one another. Beam theory provided an initial estimate of the wrench's mechanical behavior, while FEM allowed me to investigate more complicated geometric features and stress concentrations.

I would continue developing my engineering skills by taking on projects that require me to learn unfamiliar concepts, seeking feedback from other engineers, and comparing theoretical predictions with experimental results.

I believe that understanding why a design behaves the way it does is just as important as obtaining a successful numerical result.

---

## 4. Appendix: MATLAB Hand Calculations

The following MATLAB code was used to calculate the mechanical performance, safety factors, weight, and material cost of the final design.

```matlab
% Requirements
M = 600;             % Maximum torque (in-lbf)
n_cycles = 10^5;     % Number of cycles
d = 1;               % Minimum deflection (in)
X_o = 2;             % Safety factor for strength
X_k = 2;             % Safety factor for crack growth
a = 0.04;            % Crack depth (in)
X_S = 1.5;           % Fatigue safety factor

%% Baseline Design
name = 'M42 Steel';
L = 16;
h = 0.45;
b = 0.5;
E = 32.0e6;
nu = 0.29;
su = 370e3;
KIC = 15e3;
sfatigue = 150e3;
rho = 0.29;
cost = 6;

%% My Design
name = 'Aluminum 7075, T6';
L = 25;
h = 0.6;
b = 0.65;
E = 10.5e6;
nu = 0.33;
su = 72.3e3;
KIC = 24.2e3;
sfatigue = 24.4e3;
rho = 0.1;
cost = 2.57;

recyclable = 'yes';
fresh_water_resistance = 'Excellent';
machinability = 'very easy';

%% Calculations

% 1. Area Moment of Inertia & Centroidal Distance
c = h / 2;
I = (b * h^3) / 12;

% 2. Maximum Bending Stress and Strength Safety Factor
sigma_max = (M * c) / I;
n_o = su / sigma_max;

% 3. Equivalent Point Load & Maximum Tip Deflection
P = M / L;
u_max = (P * L^3) / (3 * E * I);

% 4. Stress Intensity Factor & Crack Safety Factor
KI = 1.12 * sigma_max * sqrt(pi * a);
n_crack = KIC / KI;

% 5. Fatigue (Fully Reversed, +/- 600)
sigma_m = 0;
sigma_a = sigma_max;
n_fatigue = sfatigue / sigma_a;

% 6. Environmental and Economic Factors
weight = rho * L * h * b;
material_cost = cost * weight;

%% Display Results

fprintf('Stress and deflection analysis\n');
fprintf('Maximum normal stress = %.2f ksi\n', sigma_max/1e3);
fprintf('Max deflection (u_max): %.3f in\n', u_max);

fprintf('Safety factor results\n');
fprintf('Safety factor for strength = %.2f\n', n_o);
fprintf('Safety factor for crack growth = %.2f\n', n_crack);
fprintf('Safety factor for fatigue = %.2f\n', n_fatigue);

fprintf('Environmental and Economic Factors\n');
fprintf('Weight = %.2f lb\n', weight);
fprintf('Material cost = $%.2f\n', material_cost);
fprintf('Recyclable, %s\n', recyclable);
fprintf('Resistance to fresh water corrosion, %s\n', ...
    fresh_water_resistance);
fprintf('Machinability rating, %s\n', machinability);
```

---

## Technologies Used

- **Autodesk Fusion** – CAD modeling and geometric design
- **ANSYS Mechanical** – Finite element analysis and structural evaluation
- **ANSYS Granta EduPack** – Material selection and property comparison
- **MATLAB** – Analytical calculations, safety factors, and design evaluation

---

[Back to Projects](../)
