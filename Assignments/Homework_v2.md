# OFF585 Homework

## Truss Members

<!-- PDF page 1 -->

### 1. Assumptions

- No bending moments.
- Simply supported.
- Only forces are transmitted.
- Therefore, there is only axial deformation and only axial stress.

### 2. Local coordinate system

> Diagram: A horizontal truss element of length $l_e$ connects local nodes 1 and 2. The axial nodal displacements are $u_1$ and $u_2$, giving 2 degrees of freedom.

<!-- PDF page 2 -->

### Global coordinate system

> Diagram: An inclined truss element connects nodes 1 and 2 in a global $x$-$y$ coordinate system. The element has the global nodal displacements $u_{x1},u_{y1},u_{x2},u_{y2}$ and the axial displacements $u_1,u_2$, giving 4 global degrees of freedom.

In the global coordinate system, each point has two coordinates, $(x,y)$. Therefore, two coordinates are needed to fully describe deformations/displacements.

In the local coordinate system, the coordinate system is aligned with the axial-deformation axis, and deformation occurs only along this axis.

Therefore, only one coordinate is required to fully describe deformations/displacements.

<!-- PDF page 3 -->

### 3. Degrees of freedom

Similarly:

- Local coordinate system: 2 DOF.
- Global coordinate system: 6 DOF.

### 4. Element stiffness with a varying cross-sectional area

$$
A_e = 0.02x + 0.01
$$

$$
\begin{aligned}
\mathbf k_e
&= \int_{V_e} \mathbf{B}^{T}\mathbf{C}\mathbf{B}\thinspace dV \\
&= \int_0^{l_e} A_e\mathbf{B}^{T}\mathbf{C}\mathbf{B}\thinspace dx \\
&= \int_0^{l_e} (0.02x+0.01)
\begin{bmatrix}
-1/l_e \\
1/l_e
\end{bmatrix}
E
\begin{bmatrix}
-1/l_e & 1/l_e
\end{bmatrix}dx \\
&= \frac{E}{l_e^2}\int_0^{l_e}
\begin{bmatrix}
1 & -1 \\
-1 & 1
\end{bmatrix}
(0.02x+0.01)\thinspace dx \\
&= \frac{E}{l_e^2}
\begin{bmatrix}
1 & -1 \\
-1 & 1
\end{bmatrix}
\left[0.01x^2+0.01x\right]_0^{l_e} \\
&= \frac{E}{l_e^2}(0.01l_e^2+0.01l_e)
\begin{bmatrix}
1 & -1 \\
-1 & 1
\end{bmatrix}.
\end{aligned}
$$

<!-- PDF page 4 -->

Notice that the displacements are linear along the element even though the cross-sectional area is increasing.

> Diagram: A plot of $u(x)$ against $x$ compares the curved actual solution with the straight-line FE approximation over $0\le x\le l_e$.

### 5. Three-element truss

**The solution here is incorrect. See additional handwritten solutions.**

> Diagram: A three-element truss has four global nodes. Element 1 is vertical from node 1 to node 2. Element 2 slopes upward-left from node 2 to node 3, and element 3 slopes upward-right from node 2 to node 4. The corresponding global degrees of freedom are $D_1,D_2$ at node 1; $D_3,D_4$ at node 2; $D_5,D_6$ at node 3; and $D_7,D_8$ at node 4. The local positive axial direction is shown on each element.

<!-- PDF page 5 -->

| Element no. | Global node 1 | Global node 2 | Global coordinates 1 | Global coordinates 2 | $l_e$ | $l_{ij}$ | $m_{ij}$ |
|---:|---:|---:|:---:|:---:|---:|---:|---:|
| 1 | 1 | 2 | $(0,0)$ | $(0,0.5)$ | $0.5$ | $0$ | $1$ |
| 2 | 2 | 3 | $(0,0.5)$ | $(-0.5,1.5)$ | $1.118$ | $-0.670$ | $0.894$ |
| 3 | 2 | 4 | $(0,0.5)$ | $(0.5,1.5)$ | $1.118$ | $0.670$ | $0.894$ |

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
&= 10^9
\begin{bmatrix}
0.58 & -0.58 \\
-0.58 & 0.58
\end{bmatrix}.
\end{aligned}
$$

<!-- PDF page 6 -->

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
-0.670 & 0.894 & 0 & 0 \\
0 & 0 & -0.670 & 0.894
\end{bmatrix}
$$

$$
\mathbf T_3=
\begin{bmatrix}
0.670 & 0.894 & 0 & 0 \\
0 & 0 & -0.670 & 0.894
\end{bmatrix}
$$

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

$$
\begin{aligned}
\bar{\mathbf{K}}_{e2}
&= \mathbf T_2^T\mathbf k_{e2}\mathbf T_2 \\
&=10^9
\begin{bmatrix}
0.260 & -0.347 & -0.260 & 0.347 \\
-0.347 & 0.464 & 0.347 & -0.464 \\
-0.260 & 0.347 & 0.260 & -0.347 \\
0.347 & -0.464 & -0.347 & 0.464
\end{bmatrix}.
\end{aligned}
$$

<!-- PDF page 7 -->

$$
\begin{aligned}
\bar{\mathbf{K}}_{e3}
&= \mathbf T_3^T\mathbf k_{e3}\mathbf T_3 \\
&=10^9
\begin{bmatrix}
0.260 & 0.347 & -0.260 & -0.347 \\
0.347 & 0.464 & -0.347 & -0.464 \\
-0.260 & -0.347 & 0.260 & 0.347 \\
-0.347 & -0.464 & 0.347 & 0.464
\end{bmatrix}.
\end{aligned}
$$

Assembling:

$$
\mathbf{K}\mathbf{D}=\mathbf{F}.
$$

<!-- PDF page 8 -->

Boundary conditions:

$$
D_5=D_6=D_7=D_8=0
$$

and, by symmetry,

$$
D_1=D_3=0.
$$

$$
10^9
\begin{bmatrix}
0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\
0 & 1.38 & 0 & -1.38 & 0 & 0 & 0 & 0 \\
0 & 0 & 0.520 & 0 & -0.260 & 0.347 & -0.260 & -0.347 \\
0 & -1.38 & 0 & 2.308 & 0.347 & -0.464 & -0.347 & -0.464 \\
0 & 0 & -0.260 & 0.347 & 0.260 & -0.347 & 0 & 0 \\
0 & 0 & 0.347 & -0.464 & -0.347 & 0.464 & 0 & 0 \\
0 & 0 & -0.260 & -0.347 & 0 & 0 & 0.260 & 0.347 \\
0 & 0 & -0.347 & -0.464 & 0 & 0 & 0.347 & 0.464
\end{bmatrix}
\begin{bmatrix}
D_1\\
D_2\\
D_3\\
D_4\\
D_5\\
D_6\\
D_7\\
D_8
\end{bmatrix}
=\mathbf{F}.
$$

Therefore,

$$
10^9
\begin{bmatrix}
1.38 & -1.38 \\
-1.38 & 2.308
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
-1000\\
0
\end{bmatrix}.
$$

$$
(1.38D_2-1.38D_4)\times10^9=-1000
$$

$$
-1.38D_2+2.308D_4=0
$$

$$
D_2=1.672D_4
$$

$$
(2.308D_4-1.38D_4)\times10^9=-1000
$$

$$
D_4=1077\times10^{-9}\ \mathrm{m}=1.077\times10^{-6}\ \mathrm{m}
$$

$$
D_2=1.8\times10^{-6}\ \mathrm{m}.
$$

---

## Beam Members

### 1. Element matrices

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



To consider axial forces in beam elements—that is, to expand the beam element to consider axial forces—we simply add the axial DOF. This is the frame element.

> Diagram: A two-node frame element has the degrees of freedom $u_1,v_1,\theta_1$ at node 1 and $u_2,v_2,\theta_2$ at node 2.

**Note:** This is acceptable only if axial and bending DOFs are not coupled.

For static frames, this is correct. However, if there is acceleration—for example, in the case of a rotating beam—the axial and bending DOFs are strongly coupled (e.g., helicopter blades).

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


### 2. Equivalent nodal forces for a point load

> Diagram: A beam of length $l$ carries a downward point load $P$ at its midpoint. Its end degrees of freedom are $v_1,\theta_1,v_2,\theta_2$.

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
&=-P
\begin{bmatrix}
\frac12\\
[2pt]
\frac{l}{8}\\
[2pt]
\frac12\\
[2pt]
-\frac{l}{8}
\end{bmatrix} +
\begin{bmatrix}
Q_1\\
0\\
Q_2\\
0
\end{bmatrix} \\
&=
\begin{bmatrix}
-\frac{P}{2}+Q_1\\
[2pt]
-\frac{Pl}{8}\\
[2pt]
-\frac{P}{2}+Q_2\\
[2pt]
\frac{Pl}{8}
\end{bmatrix}.
\end{aligned}
$$


### 3. Three-node beam

> Diagram: A beam has nodes 1, 2, and 3. An upward reaction $Q_1$ acts at node 1, a downward point load $P$ acts at node 2, and an upward reaction $Q_3$ acts at node 3.

In the global coordinate system,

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

### 4. Polynomial order

Only one element is needed.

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

## Frame Members



### 1. Coupling of axial and bending DOFs

Axial DOFs are not coupled to the bending DOFs. This is acceptable for static problems.

When there are large accelerations in the axial direction—for example, in the case of a rotating beam—the assumption will no longer be valid.

> Diagram: A rotating beam experiences a centrifugal force along its axial direction.

In this case, we will get an axial stiffening effect; i.e., the beam will become stiffer in bending. Therefore, axial DOFs are coupled to the bending DOFs.


### 2. Planar problem

In a planar problem, we have $\bar{x}$, $\bar{y}$, and $\theta$.

The frame element has $x$, $y$, and $\theta$.

We can see that $\theta_{\mathrm{global}}$ is aligned with $\theta_{\mathrm{local}}$. Therefore, there is no transformation.


### 3. MATLAB

Check MATLAB code.
