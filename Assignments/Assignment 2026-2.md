
> [!IMPORTANT]
> **Important**
>
>Only the questions marked as mandatory need to be worked on and submitted to canvas


---
# **1. Truss members**
![|300](figs/FEM_EQ1_yihan.png)

1.     What are the characteristics of the joints in a truss structure and what are the effects of this on the deformation and stress properties in a truss element? **(mandatory)**

2.     How many DOFs does a two-nodal, planar truss element have in its local coordinate system, and in the global coordinate system? Why is there a difference in DOFs in these two coordinate systems? **(mandatory)**

3.     How many DOFs does a two-nodal, space truss element have in its local coordinate system, and in the global coordinate system? Why is there such a difference? **(mandatory)**

4.     Write down the expression for the element stiffness matrix, ke, with Young’s modulus, E, length, le, and cross-sectional area, A = 0.02x + 0.01. (Note: non-uniform cross-sectional area.) _(optional)_

5.     Work out the displacements of the truss structure shown in Figure 4.9. All the truss members are of the same material (E = 69.0GPa) and with the same cross-sectional area of 0.01 m2. _(optional)_
![|300](figs/FEM_EQ1_yihan.png)





---
# 2. **Beam members**


1.     How would you formulate a beam element that also carries axial forces? _(optional)_


2.     Calculate the force vector for a simply supported beam subjected to a vertical force at the middle of the span, when only one beam element is used to model the beam. _(optional)_

![|300](figs/FEM_EQ2-1_yihan.png)


3.     Calculate the force vector for a simply supported beam subjected to a vertical force at the middle of the span, when two beam elements of equal length are used to model the beam. _(optional)_

![|350](figs/FEM-EQ2-2_yihan.png)


4.     For a cantilever beam subjected to a vertical force at its free end, how many elements should be used to obtain the exact solution for the deflection of the beam? _(optional)_








---
# 3.**Frame members**

![|300](figs/FEM_EQ3_yihan.png)

1.     Explain why the superposition technique can be used to formulate the frame elements simply using the formulations of the truss and beam elements. On what conditions will this superposition technique fail? **(mandatory)**

2.     In the transformation from the local coordinate system to the global coordinate system in a planar frame, does the rotation degree of freedom undergo any transformation? Why? **(mandatory)**

3.     Work out the displacements of the planar frame structure shown in Figure 6.12. All the members are of the same material (E = 69.0GPa, ν = 0.33) and with circular cross-sections. The areas of the cross-sections are 0.01$m^2$. **(mandatory)**

> [!TIP]
> **Hint**
>
>Applying symmetric condition from the start, assuming element rotation is negligible first. (If having time, can consider including rotations)
