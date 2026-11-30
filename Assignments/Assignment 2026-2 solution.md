

> [!IMPORTANT]
> **Important**
>
>Only the questions marked as mandatory need to be worked on and submitted to canvas


---
# **1. Truss members**

> [!NOTE]
> **Question**
1.     What are the characteristics of the joints in a truss structure and what are the effects of this on the deformation and stress properties in a truss element? **(mandatory)**

> [!TIP]
> **Solution**
>
>No bending moments; the structure is simply supported; Only forces (not bending moments or torques) are transmitted, leading to only axial deformations and axial stresses.


> [!NOTE]
> **Question**
2.     How many DOFs does a two-nodal, planar  truss (bar) element have in its local coordinate system, and in the global coordinate system? Why is there a difference in DOFs in these two coordinate systems? **(mandatory)**

> [!TIP]
> **Solution**
>
> For local coordinate, two DoFs at each node.
> In global coordinate, with two DoFs in global $x$ and $y$ axis, for two nodes, there are in total 4 DoFs.
>
> In the global coordinate system, each point has 2 values to describe its position $(x,y)$, which is needed to fully describe the deformations.
> In the local coordinate system, the coordinate system is aligned with the axial deformational direction. The deformation only occurs along this axis.

> [!NOTE]
> **Question**
3.     How many DOFs does a two-nodal, space truss element have in its local coordinate system, and in the global coordinate system? Why is there such a difference? **(mandatory)**

> [!TIP]
> **Solution**
>
> For local coordinate, two DoFs at each node.
> In global coordinate, with three DoFs in global $x, y$ and $z$ axis, for two nodes, there are in total 6 DoFs.



> [!NOTE]
> **Question**
4.     Write down the expression for the element stiffness matrix, $\mathbf k_e$, with Young’s modulus, E, length, le, and cross-sectional area, A = 0.02x + 0.01. (Note: non-uniform cross-sectional area.) _(optional)_

> [!TIP]
> **Solution**

$$A_e = 0.02 x + 0.01$$

$$\mathbf k_e = \int_{V_e}  \mathbf{B}^T \mathbf{C}\mathbf{B} \hspace{0.28em}dV$$

The differentiation of the volume $dV = A_e dx$

$$
\begin{aligned}
\mathbf k_e &= \int_{l_e} \mathbf A_e \mathbf{B}^T \mathbf{C}\mathbf{B} \hspace{0.28em}dx \\
&= \int_{l_e}  (0.02 x + 0.01) \begin{bmatrix} -1/l_e \\
1/l_e\end{bmatrix}\mathbf{C}\begin{bmatrix} -1/l_e & 1/l_e\end{bmatrix}\hspace{0.28em}dx \\
&= \frac{E}{l^2_e}\int_{l_e} \begin{bmatrix} 1 & -1 \\
-1 & 1\end{bmatrix} (0.02 x + 0.01) \hspace{0.28em}dx \\
&= \frac{E}{l^2_e} \begin{bmatrix} 1 & -1 \\
-1 & 1\end{bmatrix} (0.01 x^2 + 0.01x)|_0^{l_e}  \\
&= \frac{E}{l^2_e} \begin{bmatrix} 1 & -1 \\
-1 & 1\end{bmatrix} (0.01 l_e^2 + 0.01l_e)
\end{aligned}
$$

> [!NOTE]
> **Question**

5.     Work out the displacements of the truss structure shown in the figure. All the truss members are of the same material (E = 69.0GPa) and with the same cross-sectional area of 0.01 m2. (**Mandatory**)

![|300](figs/FEM_EQ1_yihan.png)


> [!TIP]
> **Solution**

==Step 1: Clarifying nodes and elements==

| Element no. | Global node 1 | Global node 2 | Global coordinates 1 | Global coordinates 2 |   $l_e$ |
| ----------: | ------------: | ------------: | :------------------: | :------------------: | ------: |
|           1 |             1 |             2 |       $(0,0)$        |      $(0,0.5)$       |   $0.5$ |
|           2 |             2 |             3 |      $(0,0.5)$       |     $(-0.5,1.5)$     | $1.118$ |
|           3 |             2 |             4 |      $(0,0.5)$       |     $(0.5,1.5)$      | $1.118$ |

==Step 2: Getting element stiffness matrix in local coordinates,==

$$
\begin{aligned}
\mathbf k_{e1}
&= \frac{(69\times10^9)(0.01)}{0.5}
\begin{bmatrix}
1 & -1 \\
-1 & 1
\end{bmatrix} \\
&= 10^9
\begin{bmatrix}
1.38 & -1.38 \\
-1.38 & 1.38
\end{bmatrix},
\end{aligned}
$$

$$
\begin{aligned}
\mathbf k_{e2}=\mathbf k_{e3}
&= \frac{(69\times10^9)(0.01)}{1.18}
\begin{bmatrix}
1 & -1 \\
-1 & 1
\end{bmatrix} \\
&= 6.17\times 10^8
\begin{bmatrix}
1 & -1 \\
-1 & 1
\end{bmatrix}.
\end{aligned}
$$

==Step 3: Finding rotating matrix,==

$$
\mathbf T_1=
\begin{bmatrix}
0 & 1 & 0 & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}
$$

$$
\mathbf T_2=
\begin{bmatrix}
-0.447 & 0.894 & 0 & 0 \\
0 & 0 & -0.447 & 0.894
\end{bmatrix}
$$

$$
\mathbf T_3=
\begin{bmatrix}
0.447 & 0.894 & 0 & 0 \\
0 & 0 & 0.447 & 0.894
\end{bmatrix}
$$

==Step 4: Applying rotational matrix to the stiffness matrix at local coordinates,==

$$
\begin{aligned}
\bar{\mathbf{K}}_{e1}
&= \mathbf T_1^T\mathbf k_{e1}\mathbf T_1 \\
&=10^9
\begin{bmatrix}
0 & 0 & 0 & 0 \\
0 & 1.38 & 0 & -1.38 \\
0 & 0 & 0 & 0 \\
0 & -1.38 & 0 & 1.38
\end{bmatrix}.
\end{aligned}
$$

For element 2

$$
\overline{\mathbf K}_{e2} = 6.17155\times10^8 \begin{bmatrix} 0.2&-0.4&-0.2&0.4\\
-0.4&0.8&0.4&-0.8\\
-0.2&0.4&0.2&-0.4\\
0.4&-0.8&-0.4&0.8 \end{bmatrix}.
$$

For element 3

$$
\overline{\mathbf K}_{e3} = 6.17155\times10^8 \begin{bmatrix} 0.2&0.4&-0.2&-0.4\\
0.4&0.8&-0.4&-0.8\\
-0.2&-0.4&0.2&0.4\\
-0.4&-0.8&0.4&0.8 \end{bmatrix}.
$$



==Step 5: Applying boundary conditions,==

$$ D_1=D_3=D_5=D_6=D_7=D_8=0, $$

the active degrees of freedom are $D_2$ and $D_4$,

$$
\begin{bmatrix} 1.38&-1.38\\
-1.38&2.367448 \end{bmatrix} 10^9 \begin{bmatrix} D_2\\
D_4 \end{bmatrix} = \begin{bmatrix} -1000\\
0 \end{bmatrix}.
$$

==Step  6: Solve the equation==

$$ 1.38D_2-1.38D_4=-10^{-6}, $$

$$ -1.38D_2+2.367448D_4=0. $$

From the second equation,

$$ D_2 =\frac{2.367448}{1.38}D_4 =1.715542D_4. $$

Substituting into the first equation gives

$$ D_4=-1.012712\times10^{-6}\ \text{m}, $$

and therefore

$$ D_2=-1.737350\times10^{-6}\ \text{m}. $$

In millimetres,

$$ \boxed{D_2=-0.001737\ \text{mm}},\qquad \boxed{D_4=-0.001013\ \text{mm}}. $$


---
# 2. **Beam members**

> [!NOTE]
> **Question**

1.     How would you formulate a beam element that also carries axial forces? _(optional)_

> [!TIP]
> **Solution**

For a truss element of length $l_e=2a$ connecting nodes 1 and 2:

$$
\mathbf k_e=\frac{EA}{l_e}
\begin{bmatrix}
1 & -1 \\
-1 & 1
\end{bmatrix}
=\frac{EA}{2a}
\begin{bmatrix}
1 & -1 \\
-1 & 1
\end{bmatrix}.
$$

$$
\mathbf m_e=\frac{A\rho(2a)}{6}
\begin{bmatrix}
2 & 1 \\
1 & 2
\end{bmatrix}
=\frac{A\rho a}{3}
\begin{bmatrix}
2 & 1 \\
1 & 2
\end{bmatrix}.
$$

For a beam element with degrees of freedom $v_1,\theta_1,v_2,\theta_2$:

$$
\mathbf K_e=\frac{EI_z}{2a^3}
\begin{bmatrix}
3 & 3a & -3 & 3a \\
3a & 4a^2 & -3a & 2a^2 \\
-3 & -3a & 3 & -3a \\
3a & 2a^2 & -3a & 4a^2
\end{bmatrix}.
$$

$$
\mathbf m_e=\frac{\rho Aa}{105}
\begin{bmatrix}
78 & 22a & 27 & -13a \\
22a & 8a^2 & 13a & -6a^2 \\
27 & 13a & 78 & -22a \\
-13a & -6a^2 & -22a & 8a^2
\end{bmatrix}.
$$


With the DOF ordering $u_1,v_1,\theta_1,u_2,v_2,\theta_2$:

$$
\mathbf K_e=
\begin{bmatrix}
\frac{EA}{2a} & 0 & 0 & -\frac{EA}{2a} & 0 & 0 \\
0 & \frac{3EI_z}{2a^3} & \frac{3EI_z}{2a^2} & 0 & -\frac{3EI_z}{2a^3} & \frac{3EI_z}{2a^2} \\
0 & \frac{3EI_z}{2a^2} & \frac{2EI_z}{a} & 0 & -\frac{3EI_z}{2a^2} & \frac{EI_z}{a} \\
-\frac{EA}{2a} & 0 & 0 & \frac{EA}{2a} & 0 & 0 \\
0 & -\frac{3EI_z}{2a^3} & -\frac{3EI_z}{2a^2} & 0 & \frac{3EI_z}{2a^3} & -\frac{3EI_z}{2a^2} \\
0 & \frac{3EI_z}{2a^2} & \frac{EI_z}{a} & 0 & -\frac{3EI_z}{2a^2} & \frac{2EI_z}{a}
\end{bmatrix}.
$$

$$
\mathbf m_e=\frac{\rho Aa}{105}
\begin{bmatrix}
70 & 0 & 0 & 35 & 0 & 0 \\
0 & 78 & 22a & 0 & 27 & -13a \\
0 & 22a & 8a^2 & 0 & 13a & -6a^2 \\
35 & 0 & 0 & 70 & 0 & 0 \\
0 & 27 & 13a & 0 & 78 & -22a \\
0 & -13a & -6a^2 & 0 & -22a & 8a^2
\end{bmatrix}.
$$

$$
\mathbf f_e=
\begin{bmatrix}
F_1\\
Q_1\\
M_1\\
F_2\\
Q_2\\
M_2
\end{bmatrix},
\qquad
\mathbf d_e=
\begin{bmatrix}
u_1\\
v_1\\
\
theta_1\\
u_2\\
v_2\\
\
theta_2
\end{bmatrix}.
$$


To consider axial forces in beam elements—that is, to expand the beam element to consider axial forces—we simply add the axial DOF. This is the frame element.

**Note:** This is acceptable only if axial and bending DOFs are not coupled.

For static frames, this is correct. However, if there is acceleration—for example, in the case of a rotating beam—the axial and bending DOFs are strongly coupled (e.g., helicopter blades).




> [!NOTE]
> **Question**

2.     Calculate the force vector for a simply supported beam subjected to a vertical force at the middle of the span, when only one beam element is used to model the beam. _(optional)_

![|300](figs/FEM_EQ2-1_yihan.png)

> [!TIP]
> **Solution**


$$
\mathbf f_e=\int_V\mathbf{N}^T\mathbf f_b\thinspace dV+\int_{S_p}\mathbf{N}^T\mathbf f_s\thinspace ds.
$$

For the point load at $\xi=0$,

$$
\mathbf f_e=\left.\mathbf{N}^T\right|_{\xi=0}(-P)+
\begin{bmatrix}
Q_1\\
0\\
Q_2\\
0
\end{bmatrix}.
$$

Recall the definitions:

$$
N_1(\xi)=\frac{1}{4}(2-3\xi+\xi^3)
$$

$$
N_2(\xi)=\frac{a}{4}(1-\xi-\xi^2+\xi^3)
$$

$$
N_3(\xi)=\frac{1}{4}(2+3\xi-\xi^3)
$$

$$
N_4(\xi)=\frac{a}{4}(-1-\xi+\xi^2+\xi^3).
$$

At $\xi=0$,

$$
N_1=\frac{1}{2},\qquad
N_2=\frac{l}{8},\qquad
N_3=\frac{1}{2},\qquad
N_4=-\frac{l}{8}.
$$

Therefore,

$$
\begin{aligned}
\mathbf f_e
&=
-P
\begin{bmatrix}
\dfrac{1}{2} \\
[2pt]
\dfrac{l}{8} \\
[2pt]
\dfrac{1}{2} \\
[2pt]
-\dfrac{l}{8}
\end{bmatrix} +
\begin{bmatrix}
Q_1 \\
[2pt]
0 \\
[2pt]
Q_2 \\
[2pt]
0
\end{bmatrix} \\
[6pt]
&=
\begin{bmatrix}
-\dfrac{P}{2}+Q_1 \\
[2pt]
-\dfrac{Pl}{8} \\
[2pt]
-\dfrac{P}{2}+Q_2 \\
[2pt]
\dfrac{Pl}{8}
\end{bmatrix}.
\end{aligned}
$$


> [!NOTE]
> **Question**
3.     Calculate the force vector for a simply supported beam subjected to a vertical force at the middle of the span, when two beam elements of equal length are used to model the beam. _(optional)_

![|350](figs/FEM-EQ2-2_yihan.png)

> [!TIP]
> **Solution**
>
>In the global coordinate system,

$$
\mathbf F_e=
\begin{bmatrix}
Q_1\\
0\\
-P\\
0\\
Q_3\\
0
\end{bmatrix}.
$$

> [!NOTE]
> **Question**
4.     For a cantilever beam subjected to a vertical force at its free end, how many elements should be used to obtain the exact solution for the deflection of the beam? _(optional)_

> [!TIP]
> **Solution**

>Only one element is needed.

The assumed displacements are of order $\xi^3$, i.e., third order, and the governing equations are

$$
Q=-EI\frac{\partial^3w}{\partial x^3}
$$

and

$$
M=-EI\frac{\partial^2w}{\partial x^2}.
$$

These are also third order. Therefore, the assumed displacements have sufficient fidelity to represent the exact solution of the beam equation.



---
# 3.**Frame members**

![|300](figs/FEM_EQ3_yihan.png)
> [!NOTE]
> **Question**
1.     Explain why the superposition technique can be used to formulate the frame elements simply using the formulations of the truss and beam elements. On what conditions will this superimposition technique fail? **(mandatory)**

> [!TIP]
> **Solution**
>
> Axial DOFs are not coupled to the bending DOFs. This is acceptable for static problems. When there are large accelerations in the axial direction—for example, in the case of a rotating beam—the assumption will no longer be valid.
>
In this case, we will get an axial stiffening effect; i.e., the beam will become stiffer in bending. Therefore, axial DOFs are coupled to the bending DOFs.




> [!NOTE]
> **Question**
2.     In the transformation from the local coordinate system to the global coordinate system in a planar frame, does the rotation degree of freedom undergo any transformation? Why? **(mandatory)**

> [!TIP]
> **Solution**
>
>In a planar problem, we have $\bar{x}$, $\bar{y}$, and $\theta$.
The frame element has $x$, $y$, and $\theta$.
 $\theta_{\mathrm{global}}$ and $\theta_{\mathrm{local}}$ are defined based on center lines that are perpendicular to the xy plane. $\theta_{\mathrm{global}}$ and $\theta_{\mathrm{local}}$ are aligned. Therefore, there is no transformation.




> [!NOTE]
> **Question**
3.     Work out the displacements of the planar frame structure shown in Figure 6.12. All the members are of the same material (E = 69.0GPa, ν = 0.33) and with circular cross-sections. The areas of the cross-sections are $0.01m^2$. (**Mandatory**)

> [!TIP]
> **Hint**
>
>Applying symmetric condition from the start, assuming element rotation is negligible.

> [!TIP]
> **Solution**

| Element no. | Global node 1 | Global node 2 | Global coordinates 1 | Global coordinates 2 |   $l_e$ |
| ----------: | ------------: | ------------: | :------------------: | :------------------: | ------: |
|           1 |             1 |             2 |       $(0,0)$        |      $(0,0.5)$       |   $0.5$ |
|           2 |             2 |             3 |      $(0,0.5)$       |     $(0.5,1.5)$      | $1.118$ |

Step 2: Getting element stiffness matrix in local coordinates,

$$
\begin{aligned}
\mathbf k_{e1}
&= \frac{(69\times10^9)(0.01/2)}{0.5}
\begin{bmatrix}
1 & -1 \\
-1 & 1
\end{bmatrix} \\
&= 6.9 \times10^8
\begin{bmatrix}
1 & -1 \\
-1 & 1
\end{bmatrix},
\end{aligned}
$$

$$
\begin{aligned}
\mathbf k_{e2}
&= \frac{(69\times10^9)(0.01)}{1.18}
\begin{bmatrix}
1 & -1 \\
-1 & 1
\end{bmatrix} \\
&= 6.17\times 10^8
\begin{bmatrix}
1 & -1 \\
-1 & 1
\end{bmatrix}.
\end{aligned}
$$

Step 3: Finding rotational matrix,

$$
\mathbf T_1=
\begin{bmatrix}
0 & 1 & 0 & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}
$$

$$
\mathbf T_2=
\begin{bmatrix}
0.447 & 0.894 & 0 & 0 \\
0 & 0 & 0.447 & 0.894
\end{bmatrix}
$$

Step 4: Applying rotational matrix to the stiffness matrix at local coordinates,

$$
\begin{aligned}
\bar{\mathbf{K}}_{e1}
&= \mathbf T_1^T\mathbf k_{e1}\mathbf T_1 \\
&=4.9\times 10^8
\begin{bmatrix}
0 & 0 & 0 & 0 \\
0 & 1 & 0 & -1 \\
0 & 0 & 0 & 0 \\
0 & -1& 0 & 1
\end{bmatrix}.
\end{aligned}
$$

$$
\begin{aligned}
\bar{\mathbf{K}}_{e2}
&= \mathbf T_2^T\mathbf k_{e2}\mathbf T_2 \\
&=6.17\times 10^8
\begin{bmatrix}
0.2 & -0.4 & -0.2 & -0.4 \\
0.4 & 0.8 & -0.4 & -0.8 \\
-0.2 & -0.4 & 0.2 & 0.4 \\
-0.4 & -0.8 & 0.4 & 0.8
\end{bmatrix}.
\end{aligned}
$$

Assembling:

$$
\mathbf{K}\mathbf{D}=\mathbf{F}.
$$

and applying boundary conditions:

$$
D_1=D_3=D_5=D_6=0
$$

We get

$$
10^8
\begin{bmatrix}
6.9 & -6.9 \\
-6.9 & 6.9+0.8\ast6.17
\end{bmatrix}
\begin{bmatrix}
D_2\\
D_4
\end{bmatrix} =
\begin{bmatrix}
F_2\\
F_4
\end{bmatrix} =
\begin{bmatrix}
-1000/2\\
0
\end{bmatrix}.
$$

$$
\mathbf{D} = \begin{bmatrix}
-0.1737 \\
-0.1012
\end{bmatrix} \times 10^{-5}
$$
