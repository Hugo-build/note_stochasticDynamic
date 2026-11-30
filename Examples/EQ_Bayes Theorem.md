
If $A$ and $B$ are two events. And they have the causal relation.
We have the joint probability:

$$P(A\cap B) = P(A)P(B|A) = P(B)P(A|B)$$

If we would like to find $P(B|A)$,
We can use 

$$P(B|A) = \frac{ P(B)P(A|B)}{P(A)}$$

If the prior for A includes only B and its conjuncture $\neg B$

$$P(A) = P(A\cap B) + P(A\cap \neg B)$$

We further have

$$P(A) = P(A|B)P(B) +P(A|\neg B)P(\neg B)$$

We can have

$$P(B|A) = \frac{ P(B)P(A|B)}{P(A)} = \frac{P(A)-P(A|\neg B)P(\neg B)}{P(A)}$$


> [!NOTE]
> **Question**
>
>The scenario is about covid test for a town.
>A town uses a rapid covid test:
>- The probability of having tested result as positive for those real infected people as $P(T+|D)=0.7$. $T+$ means the tested result to be positive, $D$ means the people really get infected.
>- There is 2\% chance of fake testing result for those who are not infected. They might be tested to be positive. $P(T+|\neg D)=0.02$,  $\neg D$ means the people do not get truely infected. 
>- The tested infection rate is $P(T+)=0.05$
>What is the estimated infection rate $P(D)$?

> [!TIP]
> **Solution**
>
>The tested positive results include both the cases:
>1. The people get infected and the test is successful.
>2. The people get not truly infected, but the test result shows positive.
>The probability of having those tested to be positive can be expanded as
>
>$$P(T+)= P(T+|D)P(D) + P(T+|\neg D)P(\neg D)$$
>
>We know that 
>
>$$P(D) = 1 - P(\neg D)$$
>
>since the people either get infected or not infected. $D$ and $\neg D$ are conjunctive.
>
>We further have:
>
>$$P(T+)= P(T+|D)P(D) + P(T+|\neg D)(1-P(D))$$
>
>Then, we can re-write the equation
>
>$$P(D)=  \frac{P(T+|\neg D) - P(T+)}{( P(T+|\neg D) -P(T+|D) )} = \frac{0.02-0.05}{0.02-0.7} = 0.044$$
>
>Therefore, the actual infection rate is lower than the testing result. The reason is the the test result has the priors--the test success or the test gives incorrect result.





