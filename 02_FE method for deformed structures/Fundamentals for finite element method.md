

![|200](Figs/FEM_truss_demo_preface.png)


> [!NOTE]
> **Note**
>
> Finite Element Method (FEM) is one widely accepted approach to make PDEs (partial differential equations) solvable with modern binary computers. The ==general FEM== can be used for solving a wide range of applications in terms of solid mechanics, fluid mechanics, heat transfer and others. In a ==narrower scope==, FEM is often referred to solving unknown displacements of solid structures. 
> 
> The FEM in modeling and solving the displacements of structures, by formulating weak form equations based on "*Hamilton principle*", converts ==strong form PDE== problem into ==ODEs== (ordinary differential equation) and finally ==algebraic equations==.  
> 
> **P.S. The PDEs are spatial and time correlated expressions. The ODEs are time dependent. Algebraic equations are solvable on the modern binary computers. **  




---
# Hamilton principle

Hamilton principle:
"At all the admissible time histories of displacement, the most accurate solution makes the Lagrangian function a minimum."

An admissible displacement must satisfy the following conditions:
- (a) the compatibility equations
- (b) the essential or kinematic boundary conditions
- (c) the conditions at initial time ($t_1$) and final time ($t_2$)

> [!IMPORTANT]
> **Important**
>
> Condition (a) --> ensures that the displacements are continuous in the problem domain.
> Condition (b) --> ensures that the displacement constraints are satisfied.
> Condition (c) --> requires that the displacement history to satisfy the constraints at the initial and final times.

Mathematically, the Hamilton's principle can be found as

$$\delta \int_{t_1}^{t_2} L \hspace{0.28em} dt = 0$$

The Lagrangian can be written as

$$L = T -\Pi + W$$

$T$ denotes the kinetic energy; $\Pi$ denotes the potential energy;  $W$ denotes the work done by external forces.

In a structural or solid mechanics problem, the kinetic energy is

$$T = \frac{1}{2} \int_V \rho \dot{\mathbf{u}}^T \dot{\mathbf{u}} \hspace{0.28em}dV$$

- $V$ is the whole volume of the objective domain
- $\mathbf{u}$ is the vector of admissible time history of displacements
- $\dot{\mathbf{u}}$ is the vector of admissible time history of velocities

The strain energy or potential energy can be written as

$$\Pi = \frac{1}{2} \int_V \boldsymbol{\epsilon}^T \sigma \hspace{0.28em}dV = \frac{1}{2} \int_V \boldsymbol{\epsilon}^T \mathbf{C} \boldsymbol{\epsilon}\hspace{0.28em}dV $$

- $\boldsymbol{\epsilon}$ is the strain vector obtained using the set of admissible time histories of displacement.


The work done by external forces can be written as 

$$W = \int_V \mathbf{u}^T f_D \hspace{0.28em} dV + \int_V \mathbf{u}^T f_s \hspace{0.28em} dS$$

- $V$ is the volume of the domain
- $S$ is the surface of solid on which the surface forces are prescribed

The Hamilton's principle allows one to simply assume any set of displacements, as long as it satisfies the three admissible conditions. 




---
# Strong and weak form

For a 3D static problem, the exact equations to be solve will be found to be:

$$
\begin{aligned}
\frac{\partial \sigma_{xx}}{\partial x} + \frac{\partial \sigma_{yx}}{\partial y} + \frac{\partial \sigma_{zx}}{\partial x} + f_x = 0\\
\frac{\partial \sigma_{xy}}{\partial y} + \frac{\partial \sigma_{yy}}{\partial y} + \frac{\partial \sigma_{zy}}{\partial y} + f_x = 0\\
\frac{\partial \sigma_{xz}}{\partial x} + \frac{\partial \sigma_{yz}}{\partial y} + \frac{\partial \sigma_{zz}}{\partial z} + f_x = 0\\
\end{aligned}
$$

The exact structural problem gives equations in partial differential equation (PDE) form. Such equation is called the **strong form** of the governing equations. The term "strong" means that the strong continuity on the dependent field variables ($u,v,w$) is required. Any assumed vector of displacements will very unlikely satisfy the strong form of the equations. 

The weak form is based on
- Energy principles (e.g. Hamilton's principle)
- weighted residual methods

**What is a weak form?**
A weak form is often an integral form and it requires a weaker continuity on the field variables ($u,v,w$). This means we can freely assume any set of displacements as long as it satisfies the energy condition, the problem is solved then. This makes the main idea behind FEM.



**Finite element method (FEM)**

![](Figs/FEM_proceedure_simple.png)




---
# Common FEM procedure

#### A) Domain discretization 

> [!NOTE]
> **Example**

![](Figs/example1_nodeConnect.png)

Numbering of nodes and  elements:

| Nodes    | 1, 2, 3, 4, 5, 6, 7 |
| -------- | ------------------- |
| Elements | 1, 2, 3, 4, 5, 6    |

Clarifying the connectivity:

| Element | Node # 1 | Node # 2 |
| ------- | :------: | :------: |
| 1       |    1     |    2     |
| 2       |    2     |    3     |
| 3       |    3     |    4     |
| 4       |    4     |    5     |
| 5       |    5     |    6     |
| 6       |    6     |    7     |

> [!NOTE]
> **Example**

![](Figs/example2_nodeConnect.png)

Numbering of nodes and  elements:

| Nodes    | 1, 2, 3, 4, 5, 6, 7 |
| -------- | ------------------- |
| Elements | 1, 2, 3, 4, 5, 6    |

Clarifying the connectivity:

| Element | Node # 1 | Node # 2 |
| ------- | :------: | :------: |
| 1       |    1     |    2     |
| 2       |    2     |    3     |
| 3       |    3     |    4     |
| 4       |    4     |    5     |
| 5       |    3     |    6     |
| 6       |    6     |    7     |

#### B) Displacement integration
The integration process is a process to ensemble the integrated equations that are established in ==local coordinations== to the ==global coordinate== system.

![](Figs/localAndGlobalCoord.png)
In the above figure, there is one global coordinate system, and for three elements, there
are three local coordinates.
For elements (members) in FEM, the weak form integrals are formulated in the local coordinate systems. The convenience is obtained due to same mathematical descriptions can be given to each element likewise. 

**Example of bar with two nodes**
Considering an element with only axial DoF at each node, it has two element-wise DoFs, as shown in the figure below.
![](../01_modeling%20floating%20system/Figs/example_1dBarShape.png)


In the weak-form sense, we construct an algebraic expression to link between the nodal displacements $\mathbf{d_e} =[u_1, u_2]^T$ and the deformation over the continuous bar element $u(x)$.
We can consider a linear operator to be multiplied from left to transfer $\mathbf{d_e}$ to $u(x)$ as

$$u(x) = \mathbf{N}(x) \hspace{0.28em}\mathbf{d_e} $$

$u(x)$ at a given $x$ is a scalar, $u(x) \in \mathbb{R}$
$\mathbf{N}(x)$ is known as the shape function, at given $x$, $\mathbf{N}(x) \in \mathbb{R}^{1\times 2}$ for $\mathbf{d_e} =[u_1, u_2]^T$ with two DoFs.

For this bar element, the shape function can be established as

$$\mathbf{N}(x) = [1-\frac{x}{l_e}, \frac{x}{l_e}]$$

$$u(x) = \mathbf{N}(x) \hspace{0.28em}\mathbf{d_e}  = [1-\frac{x}{l_e},\hspace{0.28em} \frac{x}{l_e}] [u_1, u_2]^T$$

> [!NOTE]
> **Question**
>
>How is $\mathbf{N}(x) = [1-\frac{x}{l_e}, \frac{x}{l_e}]$ obtained?

In the weak-form context, we use a set of assumed displacements to satisfy the Hamilton's principle. With two nodes at a bar element, the linear approximation makes sense, since two points can confirm a straight line. We can try to write

$$
u^h(x) = \alpha_0 + \alpha x = [1 \hspace{0.28em}x] \begin{bmatrix}\alpha_0 \\
\alpha_1\end{bmatrix}
$$

And we have:
(i) At $x = 0$, 

$$u |_{x=0} = u_1$$

(i) At $x=l_e$, 

$$u |_{x=l_e} = u_2$$

This two boundary conditions can help us to establish two equations with two unknowns, as

$$
\begin{bmatrix}1&0 \\
1&l_e\end{bmatrix}\begin{bmatrix}\alpha_0 \\
\alpha_1\end{bmatrix} = \begin{bmatrix}u_1 \\
u_2\end{bmatrix}
$$

$$
\begin{bmatrix}\alpha_0 \\
\alpha_1\end{bmatrix}= \begin{bmatrix}1&0 \\
-1/ l_e& 1/l_e\end{bmatrix} \begin{bmatrix}u_1 \\
u_2\end{bmatrix}
$$

$$
u^h(x) = [1 \hspace{0.28em}x] \begin{bmatrix}\alpha_0 \\
\alpha_1\end{bmatrix} = [1 \hspace{0.28em}x] \begin{bmatrix}1&0 \\
-1/ l_e& 1/l_e\end{bmatrix} \begin{bmatrix}u_1 \\
u_2\end{bmatrix}
$$

We process $[1 \hspace{0.28em}x] \begin{bmatrix}1&0 \\ -1/ l_e& 1/l_e\end{bmatrix}$ first, and can get

$$
u^h(x) =  \begin{bmatrix} 1-\frac{x}{l_e}& \frac{x}{l_e}\end{bmatrix}\begin{bmatrix}u_1 \\
u_2\end{bmatrix}
$$

We get the shape function here as

$$\mathbf{N}(x) = [1-\frac{x}{l_e}, \frac{x}{l_e}]$$


#### C) Formulation of FE equations in local coordinate systems

The potential energy of an element can be written as

$$
\begin{aligned}\Pi_e &= \frac{1}{2} \int_{V_e} \boldsymbol{\epsilon}^T \mathbf{C}\boldsymbol{\epsilon} \hspace{0.28em}\hspace{0.28em}dV_e \\
&= \frac{1}{2} \int_{V_e} \mathbf{d_e}^T \mathbf{B}^T \mathbf{C}\mathbf{B} \mathbf{d_e}\hspace{0.28em}\hspace{0.28em}dV_e\\
& = \frac{1}{2} \int_{V_e} \boldsymbol{\epsilon}^T \mathbf{C}\boldsymbol{\epsilon} \hspace{0.28em}\hspace{0.28em}dV_e \\
&= \frac{1}{2} \mathbf{d_e}^T \left( \int_{V_e} \mathbf{B}^T \mathbf{C}\mathbf{B}\hspace{0.28em}\hspace{0.28em}dV_e \right)\mathbf{d_e}
\end{aligned}
$$

The strain vector can be approximated as

$$
\begin{aligned}\boldsymbol{\epsilon} &= \mathbf{B} \hspace{0.28em}\mathbf{d_e} \\
&= \mathbf{L} \mathbf{N}\hspace{0.28em}\mathbf{d_e} \\
&= \mathbf{L} \mathbf{u}
\end{aligned}
$$

(For a bar element, $\mathbf{L} = \frac{\partial}{\partial x}$ )
Therefore, if the integral can be resolved

$$\mathbf k_e = \int_{V_e} \mathbf{B}^T \mathbf{C}\mathbf{B}\hspace{0.28em}\hspace{0.28em}dV_e $$

the potential energy can be noted as an algebraic form as

$$\Pi_e = \frac{1}{2}  \mathbf{d_e}^T \mathbf{k_e} \mathbf{d_e}$$

Similarly, the kinetic energy can be written as

$$
\begin{aligned}T &= \frac{1}{2} \int_{V_e} \rho \dot{\mathbf{u}}^T \dot{\mathbf{u}} \hspace{0.28em}dV_e\\
&= \frac{1}{2} \int_{V_e} \rho \hspace{0.28em}\dot{\mathbf{d_e}}^T {\mathbf{N}}^T{\mathbf{N}}\dot{\mathbf{d_e}} \hspace{0.28em}dV_e\\
&= \frac{1}{2} \dot{\mathbf{d_e}}^T \left(\int_{V_e} \rho \hspace{0.28em}{\mathbf{N}}^T{\mathbf{N}} \hspace{0.28em}dV_e \right)\dot{\mathbf{d_e}}
\end{aligned}
$$

If the integral can be resolved,

$$\mathbf m_e = \int_{V_e} \rho \hspace{0.28em}{\mathbf{N}}^T{\mathbf{N}} \hspace{0.28em}dV_e $$

the potential energy can be noted as an algebraic form as

$$T = \frac{1}{2}  \dot{\mathbf{d_e}}^T \mathbf{m_e} \dot{\mathbf{d_e}} $$

The work done by external force can be noted as

$$
\begin{aligned}
W &= \int_{V_e}  \hspace{0.28em}{\mathbf{u}}^T{\mathbf{f_D}} \hspace{0.28em}dV_e + \int_{S_e}  \hspace{0.28em}{\mathbf{u}}^T{\mathbf{f_S}} \hspace{0.28em}dS_e\\
&=\int_{V_e}  \hspace{0.28em}{\mathbf{d_e}}^T \mathbf{N}^T{\mathbf{f_D}} \hspace{0.28em}dV_e + \int_{S_e}  \hspace{0.28em}{\mathbf{d_e}}^T \mathbf{N}^T{\mathbf{f_S}} \hspace{0.28em}dS_e \\
&={\mathbf{d_e}}^T\left(\int_{V_e}  \hspace{0.28em} \mathbf{N}^T{\mathbf{f_D}} \hspace{0.28em}dV_e\right) + {\mathbf{d_e}}^T\left(\int_{S_e}  \hspace{0.28em} \mathbf{N}^T{\mathbf{f_S}} \hspace{0.28em}dS_e \right)\\
\end{aligned}
$$

Then, the total nodal forces can be noted as

$$\mathbf{f_e} = \mathbf{F_D} + \mathbf{F_S}$$

$$\int_{V_e}\mathbf{N}^T\mathbf{f_D} \hspace{0.28em}d V_e = \mathbf{F_D}$$

$$\int_{S_e}\mathbf{N}^T\mathbf{f_S} \hspace{0.28em}d S_e = \mathbf{F_S}$$

With the Kinetic energy $T$, potential energy $\Pi$, and work done by external nodal forces $W$, the
Lagrangian function can be written as

$$L = T - \Pi + W$$

$$L = \frac{1}{2}  \dot{\mathbf{d_e}}^T \mathbf{m_e} \dot{\mathbf{d_e}} - \frac{1}{2}  \mathbf{d_e}^T \mathbf{k_e} \mathbf{d_e} + \mathbf{d_e}^T\mathbf{f_e}$$

Applying Hamilton's principle, 

$$\delta \int_{t_1}^{t_2} L \hspace{0.28em} dt = 0$$

The next is to substitute the Lagrangian with each term, 

$$\delta \int_{t_1}^{t_2} \left( \frac{1}{2}  \dot{\mathbf{d_e}}^T \mathbf{m_e} \dot{\mathbf{d_e}} - \frac{1}{2}  \mathbf{d_e}^T \mathbf{k_e} \mathbf{d_e} + \mathbf{d_e}^T\mathbf{f_e}\right) \hspace{0.28em} dt = 0$$

The differentiation operation $\delta$ can be moved inside the integrals, 

$$ \int_{t_1}^{t_2}  \delta  \dot{\mathbf{d_e}}^T \mathbf{m_e} \dot{\mathbf{d_e}} \hspace{0.28em} dt- \int_{t_1}^{t_2} \delta \mathbf{d_e}^T \mathbf{k_e} \mathbf{d_e} \hspace{0.28em} dt+ \int_{t_1}^{t_2} \delta \mathbf{d_e}^T\mathbf{f_e} \hspace{0.28em} dt = 0$$

The term $\int_{t_1}^{t_2}  \delta  \dot{\mathbf{d_e}}^T \mathbf{m_e} \dot{\mathbf{d_e}}$ can be expanded, leading to

$$\delta\mathbf{d_e}^T \mathbf{m_e} \dot{\mathbf{d_e}} |^{t_2}_{t_1}-\int_{t_1}^{t_2}  \delta  {\mathbf{d_e}}^T \mathbf{m_e} \ddot{\mathbf{d_e}} \hspace{0.28em} dt- \int_{t_1}^{t_2} \delta \mathbf{d_e}^T \mathbf{k_e} \mathbf{d_e} \hspace{0.28em} dt+ \int_{t_1}^{t_2} \delta \mathbf{d_e}^T\mathbf{f_e} \hspace{0.28em} dt = 0$$

$\delta\mathbf{d_e}^T \mathbf{m_e} \dot{\mathbf{d_e}} |^{t_2}_{t_1}$ can be taken as zero since it is a differentiation term with $\delta$, being very small value. Then, we can have

$$-\int_{t_1}^{t_2}  \delta  {\mathbf{d_e}}^T \mathbf{m_e} \ddot{\mathbf{d_e}} \hspace{0.28em} dt- \int_{t_1}^{t_2} \delta \mathbf{d_e}^T \mathbf{k_e} \mathbf{d_e} \hspace{0.28em} dt+ \int_{t_1}^{t_2} \delta \mathbf{d_e}^T\mathbf{f_e} \hspace{0.28em} dt = 0$$

It can be further organized as

$$ \int_{t_1}^{t_2}  \delta  {\mathbf{d_e}}^T \left(-\mathbf{m_e} \ddot{\mathbf{d_e}} \hspace{0.28em} - \mathbf{k_e} \mathbf{d_e} \hspace{0.28em} +\mathbf{f_e} \right)\hspace{0.28em} dt = 0$$

If a function is integrable, it can be differentiated.

$$   \delta  {\mathbf{d_e}}^T \left(-\mathbf{m_e} \ddot{\mathbf{d_e}} \hspace{0.28em} - \mathbf{k_e} \mathbf{d_e} \hspace{0.28em} +\mathbf{f_e} \right)\hspace{0.28em}  = 0$$

For $\delta  {\mathbf{d_e}}^T$ with non zeros,

$$-\mathbf{m_e} \ddot{\mathbf{d_e}} \hspace{0.28em} - \mathbf{k_e} \mathbf{d_e} \hspace{0.28em} +\mathbf{f_e} = 0$$

$$\mathbf{m_e} \ddot{\mathbf{d_e}} \hspace{0.28em} + \mathbf{k_e} \mathbf{d_e} \hspace{0.28em} =\mathbf{f_e}$$

This is the dynamic equilibrium in local coordinate system. 
The static equilibrium can be found as

$$ \mathbf{k_e} \mathbf{d_e} \hspace{0.28em} =\mathbf{f_e}$$



#### D) Coordinate transformation to the global coordinate system

The transformation of coordinate system is often done by 

$$d_e = T D_e$$

$$f_e = T F_e$$

**Static problem:**
If it is static problem, for an element with $n$ DoFs,
$\mathbf{k_e}\in \mathbb{R}^{n\times n}$, $\mathbf{d_e}\in \mathbb{R}^{n\times 1}$, $\mathbf{f_e}\in \mathbb{R}^{n\times 1}$, the static equilibrium is found to be

$$\mathbf{k_e} \mathbf{d_e} = \mathbf{f_e}$$

Considering expanding local response and force to the global coordinate, it can be written as

$$\mathbf{k_e} \mathbf{T}\mathbf{D_e} = \mathbf{T}\mathbf{F_e}$$

To make the right hand side (RHS) of the linear equation to contain $\mathbf{F_e}$ only,

$$\mathbf{T}^T\mathbf{k_e} \mathbf{T}\mathbf{D_e} = \mathbf{T}^T\mathbf{T}\mathbf{F_e}$$

The $\mathbf{T}^T\mathbf{T}$ is $\mathbf{I}$-the identity matrix for the transform matrix $\mathbf{T}$.

$$[\mathbf{T}^T\mathbf{k_e} \mathbf{T}]\mathbf{D_e} = \mathbf{F_e}$$

**Dynamic problem:**
Considering a damping free case dynamic equilibrium:

$$\mathbf{m_e} \mathbf{\ddot d_e} + \mathbf{k_e} \mathbf{d_e} = \mathbf{f_e}$$

$$\mathbf{m_e} \mathbf{T}\mathbf{\ddot D_e}+\mathbf{k_e} \mathbf{T}\mathbf{D_e} = \mathbf{T}\mathbf{F_e}$$

Multiplying $\mathbf{T}^T$ to the left hand side,

$$\mathbf{T}^T\mathbf{m_e} \mathbf{T}\hspace{0.28em}\mathbf{\ddot D_e} + \mathbf{T}^T\mathbf{k_e} \mathbf{T}\hspace{0.28em}\mathbf{D_e} = \mathbf{T}^T\mathbf{T} \hspace{0.28em}\mathbf{F_e}$$

$$\mathbf{T}^T\mathbf{m_e} \mathbf{T}\hspace{0.28em}\mathbf{\ddot D_e} + \mathbf{T}^T\mathbf{k_e} \mathbf{T}\hspace{0.28em}\mathbf{D_e} =  \hspace{0.28em}\mathbf{F_e}$$

Let 
- $\mathbf{T}^T\mathbf{m_e} \mathbf{T} = \mathbf{M_e}$,
- $\mathbf{T}^T\mathbf{k_e} \mathbf{T} = \mathbf{K_e}$,

$$\mathbf{M_e}\hspace{0.28em}\mathbf{\ddot D_e} + \mathbf{K_e}\hspace{0.28em}\mathbf{D_e} =  \hspace{0.28em}\mathbf{F_e}$$

The $\mathbf{k_e}$ matrices can be unified as long as same types of elements are used in individual local coordinates. The global form $\mathbf{K_e}$ are often different between elements. Using local coordinate to derive equilibrium (algebraic equations using Hamilton principle) is convenient due to the unified expressions. For the overall equilibrium in global coordinate, only transform matrices and assembly are needed.



#### E) Assembly in global coordinate system

The example problem can be found as follows:
![](Figs/example1_assembly.png)
There are 2 bar (truss) elements connected at three nodes. 
There are 2 DoFs per element, and in total 3 DoFs for the structure. 

We may have global stiffness martix for element 1 as:

$$
\mathbf{K_e}^{(1)} = \begin{bmatrix}
K_{11}^{(1)}& K_{12}^{(1)}\\
K_{21}^{(1)}& K_{22}^{(1)}
\end{bmatrix}
$$

$$
\mathbf{D_e}^{(1)} = \begin{bmatrix}
D_{1}\\
D_{2}
\end{bmatrix}
$$

$$
\mathbf{F_e}^{(1)} = \begin{bmatrix}
F_{1}\\
F_{2}
\end{bmatrix}
$$


We may have global stiffness martix for element 2 as:

$$
\mathbf{K_e}^{(2)} = \begin{bmatrix}
K_{22}^{(2)}& K_{23}^{(2)}\\
K_{32}^{(2)}& K_{33}^{(2)}
\end{bmatrix}
$$

$$
\mathbf{D_e}^{(2)} = \begin{bmatrix}
D_{2}\\
D_{3}
\end{bmatrix}
$$

$$
\mathbf{F_e}^{(2)} = \begin{bmatrix}
F_{2}\\
F_{3}
\end{bmatrix}
$$

The assembly can be found as 

$$
\mathbf{K} = \begin{bmatrix}
K_{11}^{(1)}& K_{12}^{(1)} & 0\\
K_{21}^{(1)}& K_{22}^{(1)} + K_{22}^{(2)}& K_{23}^{(2)}\\
0 & K_{32}^{(2)}& K_{33}^{(2)}
\end{bmatrix}
$$

$$
\mathbf{D} = \begin{bmatrix}
D_{1}\\
D_{2}\\
D_{3}
\end{bmatrix}
$$

$$
\mathbf{F} = \begin{bmatrix}
F_{1}\\
F_{2}\\
F_{3}
\end{bmatrix}
$$

For dynamic problem, 

$$
\mathbf{M_e}^{(1)} = \begin{bmatrix}
M_{11}^{(1)}& M_{12}^{(1)}\\
M_{21}^{(1)}& M_{22}^{(1)}
\end{bmatrix};\hspace{0.28em}\hspace{0.28em}
\mathbf{M_e}^{(2)} = \begin{bmatrix}
M_{22}^{(2)}& M_{23}^{(2)}\\
M_{32}^{(2)}& M_{33}^{(2)}
\end{bmatrix}
$$

$$
\mathbf{M} = \begin{bmatrix}
M_{11}^{(1)}& M_{12}^{(1)} & 0\\
M_{21}^{(1)}& M_{22}^{(1)} + M_{22}^{(2)}& M_{23}^{(2)}\\
0 & M_{32}^{(2)}& M_{33}^{(2)}
\end{bmatrix}
$$


#### F) Solve the  problem

**(i) Linear static problem**:

$$\mathbf{D} = \mathbf{K}^{-1} \mathbf{F}$$

**(ii) Linear dynamic problem**:

If damping exists in the force and it can be approximated to be linear, the equation can be written as

$$\mathbf{M}\mathbf{\ddot{D}} + \mathbf{K}\mathbf{{D}} = \mathbf{F} - \mathbf{C}\mathbf{\dot{D}}$$

$$\mathbf{M}\mathbf{\ddot{D}} + \mathbf{C}\mathbf{\dot{D}} +\mathbf{K}\mathbf{{D}} = \mathbf{F}$$

For harmonic loads $\mathbf{F}$, 

$$\mathbf{D}(\omega) = [\omega^2\mathbf{M} + i\omega\mathbf{C} + \mathbf{K}]^{-1}\hspace{0.28em} \mathbf{F}(\omega)$$



**(iii) Eigen value problem:**
For undamped free vibration:

$$\mathbf{M}\mathbf{\ddot{D}} +\mathbf{K}\mathbf{{D}} = \mathbf{0}$$

Harmonic motion $\mathbf{D}(t) = \boldsymbol{\phi}sin(\omega t + \theta)$, $\mathbf{\ddot{D}}(t) = -\omega^2\boldsymbol{\phi}sin(\omega t + \theta)$, 
satisfy this equation.
Then, we have 

$$(\mathbf{K}- \omega^2\mathbf{M})\boldsymbol{\phi} = \mathbf{0}$$

We let $\lambda = \omega^2$, and we multiply $\mathbf{M}^{-1}$ to the right

$$(\mathbf{K}\mathbf{M}^{-1} - \mathbf{\lambda}\mathbf{M} \mathbf{M}^{-1}) \boldsymbol{\phi}= 0$$

$$(\mathbf{K}\mathbf{M}^{-1} - \mathbf{\lambda}\mathbf{I}) \boldsymbol{\phi}= 0$$

We let $\mathbf{A} = \mathbf{K}\mathbf{M}^{-1}$,

$$(\mathbf{A} - \mathbf{\lambda}\mathbf{I}) \boldsymbol{\phi}= 0$$

This equation is about the definition of eigen value.  $\lambda$ is the eigen value of $\mathbf{A}$ matrix.
The eigen modes can be found by finding the eigen values (natural frequencies) by:

$$det(\mathbf{A} - \mathbf{\lambda} \mathbf{I} ) = 0$$

equivalent to solve 

$$det(\mathbf{K} - \mathbf{\omega^2} \mathbf{M} ) = 0$$

With each eigen value $\lambda_j$, the eigen vectors solved by imposing $\lambda_j$ to

$$(\mathbf{A} - \mathbf{\lambda_j}\mathbf{I}) \boldsymbol{\phi_j}= 0$$

and solve $\boldsymbol{\phi_j}$.
Each mode represents individual and independent vibration mode. Each mode can be written into an ODE as

$$\ddot q_j + 2\zeta_i\omega_j \dot q_j + \omega_j^2 q_j = \frac{\boldsymbol\phi_j \mathbf{F}(t)}{\boldsymbol{\phi}^T_j \mathbf{M} \boldsymbol\phi_j}$$

Each $q_j$ is a harmonic function $q_j = sin(\omega_j t + \theta_j)$, if $\mathbf{F}(t)$ is a vector of harmonic load functions.

> [!IMPORTANT]
> **Important**
>
> Such an ODE is in similar form to the equations in [[Modeling single-DoF Linear System]]. The eigen frequency (natural frequency) is the frequency about the vibrational mode. The DAF or amplitude of transfer function for such linear ODE finds its peak at natural frequency. For structures such as a tower for wind turbine, the exact damping is not certain. Resonance can be an issue for low damping scenarios.



---
# Summary

The course introduces the finite element method (FEM) applied to simple bars, beams and frame structures, which are often used for modeling marine structures.

```mermaid
flowchart LR
Loads --> Structure --> stresses --> strains
```

**(1)**
The loads (or forces) can be ==static== or ==dynamic==.
Solids can be elastic or plastic.
- Elastic: deformation disappears when it is off-loaded.
- Plastic: deformation cannot recover when unloaded.

**(2)**
The main focus of this course is about linear elastic materials. This means the stress $\sigma$ and strain $\epsilon$ are linearly dependent. It is often written to $\sigma = E\epsilon$, as the constitutional relation, where $E$ is the Young's module of the material.

**(3)**
The material properties can be ==anisotropic== or ==isotropic==.
- Anisotropic: material property varies with direction (e.g. composite materials can have anisotropic properties)
- Isotropic: material property independent of direction, giving unified parameters to describe the material, such as $E$-Young's module, and $\gamma$-Poisson's ratio.

**(4)**
The structures have their boundary conditions (BC), which can be either force type BC, or displacement type. 

**(5)**
In summary, a structure problem consists of 
- forces/loads
- material properties
- structural configuration (geometry or connections)
- boundary condition