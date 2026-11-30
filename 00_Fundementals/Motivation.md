
# Warm ups

Binomial distributions:
[A Secret Weapon for Predicting Outcomes: The Binomial Distribution (youtube.com)](https://www.youtube.com/watch?v=6YzrVUVO9M0)
[Binomial distributions | Probabilities of probabilities, part 1 (youtube.com)](https://www.youtube.com/watch?v=8idr1WZ1A7Q)

> [!NOTE]
> **Note**
>
>The number of combinations when choosing k numbers from a set of n numbers can be calculated using the combination function:
> $$^kC_n = \binom{n}{k} = \frac{n!}{k!(n-k)!}$$
> The number of sets of 7 numbers out of 34 is:
> $$M = \frac{34!}{7!(34-7)!} = 5379616$$








---
# Randomness in Physical World

[Randomness - Wikipedia](https://en.wikipedia.org/wiki/Randomness)
Randomness can be found everywhere in our physical world.
Some examples of randomness you might encounter in everyday life:

> [!NOTE]
> **Example**
>
>1. **Shuffling a Deck of Cards**: When you shuffle a deck of cards, the order of the cards becomes random. Each shuffle creates a new, unpredictable sequence, making it difficult to predict the exact arrangement of the cards.
>2. **Rolling Dice**: When you roll a die, the outcome is random. You cannot predict with certainty which number will land face up, making dice rolling a classic example of randomness in games.
>3. **Flipping a Coin**: Flipping a coin results in either heads or tails, and the outcome is random each time you flip it. While the probabilities are known (50/50), the exact result of each flip is unpredictable.
>4. **Lottery Draws**: Lottery numbers are drawn randomly, meaning that every ticket has an equal chance of winning. The outcome is entirely based on chance, with no way to predict the winning numbers. 
>5. **Traffic Light Timing**: While traffic lights follow set patterns, the amount of time you might wait at a red light can feel random, especially when factors like pedestrian crossings or emergency vehicles alter the timing unexpectedly.
>6. **Weather Variability**: While weather forecasts can predict general trends, the exact weather at a specific time can still be somewhat random. For example, a sudden shower might occur even on a day predicted to be mostly sunny.
>7. **Cloud Shapes**: The shapes of clouds are random and constantly changing, driven by complex atmospheric processes. No two clouds are exactly alike, and their forms can be unpredictable.
>8. **Encountering a Friend in Public**: Bumping into someone you know while out in public, like at a store or on the street, can feel random. It's a chance occurrence, especially in a large city.
>9. **Random Phone Calls or Messages**: Sometimes, you might receive a call or message from someone unexpectedly. This can be due to a variety of factors, but from your perspective, it's a random event.
>10. **Finding Money on the Ground**: Coming across a coin or a bill on the ground is a random event. You can’t predict when or where you might find money, and it’s often just a matter of chance.

These examples show how randomness plays a role in many everyday situations, creating uncertainty and unpredictability in our lives.

Here are some examples of randomness that can impact production safety in real-life industrial or manufacturing settings:
> [!NOTE]
> **Example**
>
>1. **Machine Failures**: Machines and equipment can experience random failures due to wear and tear, manufacturing defects, or unexpected stresses. Even with regular maintenance, some breakdowns are unpredictable, posing safety risks if they occur during critical operations.
>2. **Human Error**: Human errors, such as pressing the wrong button, misreading a gauge, or forgetting a step in a procedure, can happen randomly. These errors can lead to accidents, equipment damage, or production disruptions.
>3. **Material Defects**: Random defects in raw materials, such as cracks in metal or impurities in chemicals, can lead to safety issues during production. These defects may not be detected until they cause a problem, such as a structural failure or a hazardous reaction.
>4. **Unexpected Power Outages**: A sudden and random power outage can disrupt production processes, potentially leading to unsafe conditions. For example, an unexpected loss of power could cause machinery to stop suddenly, creating risks for workers near the equipment.
>5. **Environmental Factors**: Random environmental factors, such as sudden changes in temperature, humidity, or wind, can impact production safety. For instance, a sudden gust of wind could blow debris into a work area, or a rapid temperature drop might cause condensation on equipment, making surfaces slippery.
>6. **Tool or Equipment Misalignment**: Random misalignments of tools or equipment, perhaps due to vibrations or minor shifts, can create unsafe conditions. For example, a slightly misaligned cutting tool could result in uneven cuts or even cause the tool to break, posing a danger to workers
>7. **Chemical Spills or Leaks**: Random leaks or spills of hazardous chemicals can occur due to faulty seals, accidental overfilling, or undetected corrosion. Such events can lead to fires, explosions, or exposure to toxic substances.
>8. **Worker Health Issues**: Unpredictable health issues among workers, such as a sudden illness or injury, can lead to safety risks. A worker becoming dizzy or fainting unexpectedly might lose control of machinery or be unable to respond to an emergency.
>9. **Supply Chain Disruptions**: Random disruptions in the supply chain, such as delayed deliveries or sudden shortages of crucial materials, can force changes in production schedules or processes, potentially leading to rushed or unsafe work practices.
>10. **Wildlife or Pest Intrusions**: Unexpected intrusions by wildlife or pests into a production facility can create safety hazards. For instance, a bird or rodent might get into machinery, causing it to jam or malfunction.
    

These examples highlight how randomness in production environments can introduce risks that require careful management to ensure safety.

---
# Return period

A return period, also known as a recurrence interval or repeat interval, is an average time or an estimated average time between events such as [earthquakes](https://en.wikipedia.org/wiki/Earthquake), [floods](https://en.wikipedia.org/wiki/Flood),(https://en.wikipedia.org/wiki/Return_period) [landslides](https://en.wikipedia.org/wiki/Landslide),(https://en.wikipedia.org/wiki/Return_period) or a [river discharge flows](https://en.wikipedia.org/wiki/Discharge_(hydrology)) to occur.

The theoretical return period between occurrences is the inverse of the average frequency of occurrence. For example, a 10-year flood has a 1/10 = 0.1 or 10% chance of being [exceeded](https://en.wikipedia.org/wiki/Frequency_of_exceedance) in any one year and a 50-year flood has a 0.02 or 2% chance of being exceeded in any one year

> [!TIP]
> **Hint**
>
>We use the example of playing lottory, and we assume an ideal case
>The number of combinations when choosing k numbers from a set of n numbers can be calculated using the combination function:
> $$^kC_n = \binom{n}{k} = \frac{n!}{k!(n-k)!}$$
> The number of sets of 7 numbers out of 34 is:
> $$M = \frac{34!}{7!(34-7)!} = 5379616$$
> We use combination instead of permutation, because order is not important for this case.
> If we buy 1 set per week.
> The probability for winning per week is
> $$P = \frac{1}{5379616} = 1.8589\times10^{-7}$$
> How about winning probability per year if we continue to do this for a year?
> $$\begin{aligned} P(\text{winning per year}) =& 1 - P(\text{no winning any week in a year})\\
> =& 1 - ^{52}C_{52}(1-P)^{52}\approx 1\times10^{-5}\end{aligned} $$
> And we can say that the return period of success is $10^5$ years.
> If we improve the condition by increasing number of sets every week
> $$P(\text{winning per year}) \approx 10^{-4} $$
> The return period becomes 10000 years.
> And if we increase the number of sets per week to 1000,
> $$P(\text{winning per year}) \approx 0.1 $$
> The return period becomes 10 years.





---
# Statistical Methods in Offshore Structure Design

> [!NOTE]
> **Question**
>
>Why do we need statistical methods?
![](Figs/offshore_field.png)
 (Source: [Subsea7](https://www.subsea7.com/en/index.html))
 In the design of offshore structures due to the inherent uncertainties and random nature of environmental loads acting on these structures. Offshore structures are subjected to complex loading conditions, such as waves, winds, and currents, which exhibit significant variability in both time and space. Statistical methods are essential for having a good overview to those uncertainties or randomness. 

The application of statistical methods allows us to:

1. Characterize the short-term and long-term statistical properties of environmental loads, such as wave height, wave period, and wind speed. This is crucial for accurately predicting the design loads that the structure must withstand. 
    
2. Estimate the probability of extreme events, such as the 100-year wave or even 10000-year wind, which are critical for the ultimate limit state (ULS) and accidental limit state (ALS) design of the structure. 
    
3. Quantify the inherent uncertainties in the environmental conditions, structural properties, and loading effects, enabling the use of reliability-based design methods to ensure the desired safety level. 
    
4. Establish appropriate safety factors and resistance factors to be applied in the design process, ensuring that the structure has the required capacity to withstand the expected loads with a high degree of confidence. 
    

The use of statistical methods is mandated by various industry standards and regulations, such as the NORSOK standards ([Forside (standard.no)](https://standard.no/)) and the Norwegian Maritime Directorate's regulations ([Norwegian Maritime Authority - Start page - Norwegian Maritime Authority (sdir.no)](https://www.sdir.no/en/)), DNV guidelines ([DNV Standards and Recommended Practices supporting cyber security](https://www.dnv.com/cybersecurity/recommended-practices/?utm_source=google&utm_medium=cpc&utm_campaign=Awareness-DSA&gad_source=1&gclid=Cj0KCQjwt4a2BhD6ARIsALgH7DoNWaEz74Ee3eFjGlCvPAiOig3T7upVWiU8KT8Bwr1Z34vocLRsr9EaAuYcEALw_wcB)) and etc., to ensure the structural safety and reliability of offshore structures. 


*Examples of design guidelines of classifications*

| Guidelines     | Title                                                                                                                                              |
| -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| ABS            | Guide for building and classing, aquaculture installations                                                                                         |
| ABS-FPI        | Rules for building and classing, floating production installations                                                                                 |
| ABS-OI         | Rules for building and classing, facilities on offshore installations                                                                              |
| ABS            | Position mooring systems                                                                                                                           |
| DNV-ST-C502    | Offshore concrete structures                                                                                                                       |
| DNV-OTG-24     | Fish escape prevention from marine fish farms                                                                                                      |
| DNV-OS-C101    | Design of offshore steel structures, general—LRFD method                                                                                           |
| DNV-OS-C102    | Offshore standard for structural design of offshore ships                                                                                          |
| DNV-OS-C103    | Structural design of column stabilised units—LRFD method                                                                                           |
| DNV-OS-C106    | Structural design of deep draught floating units—LRFD method                                                                                       |
| DNV-OS-C201    | Offshore standard for structure design of offshore units—WSDmethod                                                                                 |
| DNV-RP-C205    | <span style="color:rgb(255, 192, 0)">Environmental conditions and environmental loads</span>                                                       |
| DNV-RP-F205    | Global performance analysis of deepwater floating structures                                                                                       |
| DNV-OS-E301    | Offshore standard for position mooring                                                                                                             |
| BV             | Rules and regulations for the classification of steel ships: Applicable to ship shaped fish farms                                                  |
| BV             | Rules for the classification of offshore units: Applicable to semisubmersible<br>fish farms or fish farms using techniques from the offshore field |


---
# Statistics over Deterministic Laws

The early development of science was dominated by deterministic laws especially in the context of classical physics. 

**Classical Physics**:
Figures like Isaac Newton introduced laws of motion and gravity that seemed to predict the behaviour of objects with absolute certainty. This deterministic view held that given enough information about a system, one could predict its future states precisely.

Another renown figure is Albert Einstein, who proposed relativity, which can predict future states of the universe more precisely than using Newton's law only. 

However, statistical works are involved in their assumptions. The gravity is found to be linear to the mass of the object with a constant. The constant was confirmed with massive experiments to be deterministic. So it was for the light speed, which is found to be a constant value. However, in reality, we found both values for gravity constant and light speed are exactly accurate over $99.999...\%$ probability, when we still hold a statistical perspective. 

**The Role of Statistics**:
Statistics initially played a limited role in physical sciences but was more prevalent in fields like biology and social sciences. The development of statistical mechanics in the 19th century, primarily through the work of James Clerk Maxwell, Ludwig Boltzmann, and Josiah Willard Gibbs, was pivotal. It showed that statistical methods could describe systems with a large number of particles, where deterministic predictions became impractical.




# Transition to a Statistical Worldview

- **Quantum Mechanics**: The advent of quantum mechanics in the early 20th century fundamentally shifted our understanding of physical laws. Quantum mechanics introduced inherent uncertainties, such as the Heisenberg Uncertainty Principle, indicating that certain properties of particles cannot be measured simultaneously with absolute precision. Probabilities replaced certainties, and statistical methods became essential in predicting quantum phenomena.
- **Chaos Theory**: Even in classical systems, the discovery of chaos theory demonstrated that deterministic systems could exhibit unpredictable behavior due to sensitive dependence on initial conditions. This unpredictability necessitated a statistical approach to understanding complex systems.



# The Role of Statistics in Modern Science

- **Data Analysis**: Statistics is indeed a fundamental tool for identifying physical laws and relationships. It helps scientists analyze experimental data, discern patterns, and infer causal relationships. For example, regression analysis and hypothesis testing are vital for validating theoretical models against empirical data.
- **Modeling Complex Systems**: In complex systems where numerous variables interact, such as climate models or financial markets, statistical methods are indispensable for modeling and predicting behavior. Machine learning, a field heavily reliant on statistics, is increasingly used to uncover patterns in large datasets and build predictive models.



# Examples of Statistical Influence

- **Physics**: In physics, statistical methods are used in fields like thermodynamics, where the macroscopic properties of systems are derived from the statistical behavior of microscopic constituents.
- **Biology and Medicine**: Statistics plays a crucial role in designing experiments, analyzing biological data, and understanding genetic correlations.
- **Social Sciences**: Here, statistics is the backbone of research, helping to understand human behavior, social trends, and economic patterns.

