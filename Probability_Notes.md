# Probability - Class Notes

**Name:** Vaghela Jayesh N....  
**Class:** A - CE  
**Enrollment No:** 20230900400518

---

## PROBABILITY - Main Concepts

### ⭐ Definition
- A measure of uncertainty of events in a random experiment.

---

### ⭐ Conditional Probability
- **The Probability of the events E** is called the conditional Probability of E given that F has already occurred, any is denoted by P(E/F).

**Formula:**
```
P(E/F) = P(E∩F)/P(F), P(F)≠0
```

---

### ⭐ Properties

1. **If E and S are the events of a simple space say,**  
   `S, P(S/F) = P(F/F) = 1`

2. **If A and B are two events in a simple space,**  
   `P(A∪B)/F) = P(A/F) + P(B/F) - P(A∩B)/F)`

3. `P(A'/B) = 1 - P(A/B)`

---

### ⭐ Random Variable
- **Real valued function whose domain is the sample space of a random experiment.**

---

### ⭐ Probability Distribution

**X:** X₁, X₂, ... Xₙ

**P(X):** P₁, P₂, ... Pₙ

**where** Pᵢ > 0, ΣPᵢ = 1, i = 1, 2, ... n

---

### ⭐ Multiplication Theorem

→ If E and F are independent, then P(E∩F) = P(E) P(F)

→ P(E/F) = P(E), P(F) ≠ 0

→ P(F/E) = P(F), P(E) ≠ 0

---

### ⭐ Total Probability

**Formula:**
```
P(A) = P(E₁)P(A/E₁) + P(E₂)P(A/E₂) + ... + P(Eₙ)P(A/Eₙ)
```

**where,** E₁, E₂, ... Eₙ are mutually exclusive and exhaustive events.

---

### ⭐ Bayes Theorem

→ **If E₁, E₂, ... Eₙ are events which constitute a Partition of sample space S,** i.e., E₁, E₂, ... Eₙ are Pairwise disjoint and E₁∪E₂∪...∪Eₙ = S and A be any event with non-zero Probability, then:

**Formula:**
```
P(Eᵢ/A) = [P(Eᵢ)P(A/Eᵢ)] / [Σ P(Eⱼ)P(A/Eⱼ)]
```

---

### ⭐ Bernoulli Trials

→ The numbers of trials should be **finite**.

→ Each trial should be **independent**.

→ Each trial should have only **two Possible outcomes** - success and failure.

→ The Probability of successes P(X=x) is also denoted by P(X) is given as:

**Formula:**
```
P(x) = ⁿCₓ qⁿ⁻ˣ pˣ, X = 0, 1, ... m (q = 1-P)
```

---

## Summary
These notes cover the fundamental concepts of Probability including:
- Basic definitions
- Conditional probability
- Key properties and theorems
- Random variables and distributions
- Multiplication, Total Probability, and Bayes theorems
- Bernoulli Trials