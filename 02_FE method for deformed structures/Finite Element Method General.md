

---
# 1. Introduction to mechanics for solids and structures


Concepts and classical theories of the mechanics of solids and structures readily available
in textbooks.

The course introduces the finite element method (FEM) applied to simple bars, beams and frame structures, which are often used for modeling marine structures.

```mermaid
flowchart LR
Loads --> Structure --> stresses --> strains
```


The loads (or forces) can be ==static== or ==dynamic==.
Solids can be elastic or plastic.
- Elastic: deformation disappears when it is off-loaded.
- Plastic: deformation cannot recover when unloaded.

The main focus of this course is about linear elastic materials. This means the stress $\sigma$ and strain $\epsilon$ are linearly dependent. It is often written to $\sigma = E\epsilon$, as the constitutional relation, where $E$ is the Young's module of the material.

The material properties can be ==anisotropic== or ==isotropic==.
- Anisotropic: material property varies with direction (e.g. composite materials can have anisotropic properties)
- Isotropic: material property independent of direction, giving unified parameters to describe the material, such as $E$-Young's module, and $\gamma$-Poisson's ratio.

The structures have their boundary conditions (BC), which can be either force type BC, or displacement type. 

In summary, a structure problem consists of 
- forces/loads
- material properties
- structural configuration (geometry or connections)
- boundary condition

---
# 2. Common structural components

Bar member/element

Beam member

plate

Shell


---
# 2. Truss, Beams and Plates



### Truss members

![|450](Figs/demo_trussMember.png)


The strain can be noted as

$$ \epsilon_x = \frac{\partial u}{\partial x} $$

The constitutive equation:

$$ \sigma = E \hspace{0.28em}\epsilon $$



---




