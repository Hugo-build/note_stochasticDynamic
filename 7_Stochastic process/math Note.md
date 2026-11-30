

## Proof of the Cauchy-Schwarz Inequality: $(E[XY])^2 \leq E[X^2]E[Y^2]$

1. Start with a quadratic function of a real variable $t$:
   $E[(X + tY)^2] \geq 0$ for all real $t$
   (This is true because the expectation of a squared random variable is always non-negative)

2. Expand the squared term:
   $E[X^2 + 2tXY + t^2Y^2] \geq 0$

3. Apply the linearity of expectation:
   $E[X^2] + 2tE[XY] + t^2E[Y^2] \geq 0$

4. This is a quadratic inequality in $t$. For it to be true for all real $t$, the discriminant must be non-positive. The discriminant is given by $b^2 - 4ac$ where $a$, $b$, and $c$ are the coefficients of the quadratic in standard form $(at^2 + bt + c)$.

5. In our case:
   $a = E[Y^2]$
   $b = 2E[XY]$
   $c = E[X^2]$

6. The discriminant being non-positive means:
   $(2E[XY])^2 - 4E[Y^2]E[X^2] \leq 0$

7. Simplify:
   $4(E[XY])^2 \leq 4E[Y^2]E[X^2]$

8. Divide both sides by 4:
   $(E[XY])^2 \leq E[Y^2]E[X^2]$

Thus, we have proved the Cauchy-Schwarz inequality: $(E[XY])^2 \leq E[X^2]E[Y^2]$