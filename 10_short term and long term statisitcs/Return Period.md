
Binomial distributions:
[A Secret Weapon for Predicting Outcomes: The Binomial Distribution (youtube.com)](https://www.youtube.com/watch?v=6YzrVUVO9M0)
[Binomial distributions | Probabilities of probabilities, part 1 (youtube.com)](https://www.youtube.com/watch?v=8idr1WZ1A7Q)

> [!NOTE]
> **Note**
>
>The number of combinations when choosing k numbers from a set of n numbers can be calculated using the combination function:
>
> $$^kC_n = \binom{n}{k} = \frac{n!}{k!(n-k)!}$$
>
> The number of sets of 7 numbers out of 34 is:
>
> $$M = \frac{34!}{7!(34-7)!} = 5379616$$


A return period, also known as a recurrence interval or repeat interval, is an average time or an estimated average time between events such as [earthquakes](https://en.wikipedia.org/wiki/Earthquake), [floods](https://en.wikipedia.org/wiki/Flood),(https://en.wikipedia.org/wiki/Return_period) [landslides](https://en.wikipedia.org/wiki/Landslide),(https://en.wikipedia.org/wiki/Return_period) or a [river discharge flows](https://en.wikipedia.org/wiki/Discharge_(hydrology)) to occur.

The theoretical return period between occurrences is the inverse of the average frequency of occurrence. For example, a 10-year flood has a 1/10 = 0.1 or 10% chance of being [exceeded](https://en.wikipedia.org/wiki/Frequency_of_exceedance) in any one year and a 50-year flood has a 0.02 or 2% chance of being exceeded in any one year

> [!TIP]
> **Hint**
>
>We use the example of playing lottory, and we assume an ideal case
>The number of combinations when choosing k numbers from a set of n numbers can be calculated using the combination function:
>
> $$^kC_n = \binom{n}{k} = \frac{n!}{k!(n-k)!}$$
>
> The number of sets of 7 numbers out of 34 is:
>
> $$M = \frac{34!}{7!(34-7)!} = 5379616$$
>
> We use combination instead of permutation, because order is not important for this case.
> If we buy 1 set per week.
> The probability for winning per week is
>
> $$P = \frac{1}{5379616} = 1.8589\times10^{-7}$$
>
> How about winning probability per year if we continue to do this for a year?
>
> $$
> \begin{aligned} P(\text{winning per year}) =& 1 - P(\text{no winning any week in a year})\\
> =& 1 - ^{52}C_{52}(1-P)^{52}\approx 1\times10^{-5}\end{aligned}
> $$
>
> And we can say that the return period of success is $10^5$ years.
> If we improve the condition by increasing number of sets every week
>
> $$P(\text{winning per year}) \approx 10^{-4} $$
>
> The return period becomes 10000 years.
> And if we increase the number of sets per week to 1000,
>
> $$P(\text{winning per year}) \approx 0.1 $$
>
> The return period becomes 10 years.



