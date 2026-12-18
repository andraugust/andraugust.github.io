---
layout: default
title: "Control Part I: Linear Systems"
published: false
---

# Control Part I: Linear Systems

* TOC
{:toc}

## Introduction

Control systems is an engineering field concerned with dynamical systems that are subject to external inputs called controls. The field is math-rich, sometimes so much so that it could reasonably be called applied math, but I think of it as closer to engineering because its core objective is to make systems do what we want them to do, rather than sit back and observe their natural behavior.

Control systems asks questions like

* Can a system be driven to an arbitrary state if we design the proper control, or are some states inherently off-limits no matter what the control?
* If we don't know the rule governing state transitions, can we infer it by watching the system evolve under a control?
* How do we design good controls, for example that minimize cost functions?

**In this post I'll answer these questions and more, focusing on linear systems**. As always, linear systems are a good starting point because a) they're relatively easy to solve analytically, b) they're a good approximation for some non-linear systems, and c) it's best to start easy :).

### The Framework

The general control framework is defined by two equations:


$$
\begin{align}
    \dot{x} &= f(x(t), u(t)) \\
    y &= h(x(t), u(t))
\end{align}
$$


* $$x \in \mathbb{R}^{n}$$ is the system's **state**. It encodes the minimum amount of information needed to determine the past and future of $$x$$ (given $$f$$ and $$u$$).
* $$u \in \mathbb{R}^{m}$$ is the **control** input, representing external influence on dynamics. Controls fall into two broad categories based on if they depend on the system's output or not. *Closed loop* control has $$u = u(y)$$, while *open loop* control has no such relation.
* $$y \in \mathbb{R}^{l}$$ is a **measurement** or **output**. It's the thing that's actually observed. It could be $$x$$ itself (in which case $$h$$ is simply ignored) or it could be something entirely different.
* $$h$$ is the **output model** relating states to measurements. $$h$$ may be many-to-one, meaning distinct states yield the same measurement, which naturally leads to questions about _state estimation_ and _observability_ that we'll discuss later.
* Last but not least $$f$$ is the **dynamics model** governing state transitions. Some texts call this the "plant" model, but "plant" is somewhat of a legacy term given the scope of control systems having broadened beyond its origin in industrial process control, so I won't use plant here.

In these notes I cover control as it applies to linear time-invariant (LTI) systems defined by


$$
\begin{equation}
\boxed{
\begin{aligned}
    \dot{x} &= Ax + Bu \\
    y &= Cx + Du
\end{aligned}
}
\end{equation}
$$


where $$A$$, $$B$$, $$C$$ and $$D$$ are real constant matrices.

### The Topic Areas

Control theory can be factored into three topic areas: structural analysis, inverse problems, and control design:

**Structural analysis** asks what the system can or will do given a particular $$f$$ and $$h$$.

* **Stability.** Does the system stay bounded, converge to equilibrium or diverge over time?
* **Controllability.** Can the system be steered from an arbitrary state to another? Note that this is a _can_ question, not a _how_ question.
* **Observability.** Can $$x$$ be reconstructed from a history of $$y$$ and $$u$$? Again, a _can_ question, not a _how_ question.

**Inverse problems** are about inferring unknown quantities from data.

* **State estimation.** Infer $$x$$ from $$(y,u)$$
* **System identification.** Infer $$(f,g)$$ from $$(y, u)$$

**Control design** is where we actually make controls.

* **Stabilization.** Design $$u(x)$$ such that $$x$$ converge to a chosen equilibrium $$x^*$$.
* **Tracking.** Design $$u$$ to make $$y$$ track a reference $$r(t)$$.
* **Optimal control.** Design $$u$$ to minimizes a cost function.
* **Adaptive control.** Do any of the items above while learning a model of the system online.

## Structural Analysis

### Stability

Stability asks what happens over time to trajectories that start close. Specifically, if trajectory $$x_1(t)$$ has initial condition $$x_0$$ while trajectory $$x_2(t)$$ has initial condition $$x_0+\delta$$ with $$\|\delta\|$$ small, stability asks what happens to $$\|x_1(t) - x_2(t)\|$$ as $$t \rarr \infty$$.

Three things that can happen:

* Small disturbances stay small. This is **bounded stability**. If you want two trajectories to stay within $$\epsilon$$ of each other there exists a starting tolerance $$\delta$$ that allows it. In other words, $$\| x_1(0) - x_2(0) \| < \delta \implies \| x_1(t) - x_2(t) \| < \epsilon$$ for all $$t \ge 0$$.
* Small disturbances die out. This is **asymptotic stability** where $$\| x_1(t) - x_2(t) \| \rarr 0$$ as $$t \rarr \infty$$.
* Small disturbances grow unbounded. This is **instability**.

For open-loop control, stability is determined entirely by $$A$$. To see why, look at how two trajectories with the same control evolve relative to each other:  $$\dot x_1 - \dot x_2 = A(x_1 - x_2)$$.  The control terms with $$B$$ cancel and we're left with just $$A$$. For closed-loop control $$u = Kx$$ and we have $$\dot x_1 - \dot x_2 = (A+BK)(x_1 - x_2)$$. Now $$B$$ and $$K$$ influence dynamics but the overall structure is the same, just with $$A+BK$$ replacing $$A$$.

Stability is about comparing two trajectories, so which do we compare? A common choice is to let one be a fixed point $$x^*$$ satisfying $$\dot{x} = 0$$ and let the other be a trajectory with initial condition close by. The dynamics of the nearby trajectory then determine whether the fixed point is stable or unstable. This is sometimes called "perturbation analysis" because it shows us what the system does when it's perturbed away from the place it tends to sit (the fixed point). The procedure is to: 

1. Find fixed points
2. Solve trajectories near them

For open-loop control, fixed points satisfy


$$
Ax^* = -B\bar u
$$


where $$\bar{u}$$ is a constant control (constant because if it weren't $$x$$ would change and therefore be unfixed). 

* If $$A$$ is invertible, there's exactly one fixed point at $$x^* = -A^{-1}B\bar{u}$$. 
* If $$A$$ is singular, there are either infinitely many fixed points or none. 

The singular case happens when some quantity in the system grows without anything pulling it back to zero. For example, consider a water tank with a drain and a faucet. Let $$x$$ be the water level and $$u$$ the faucet flow rate, so $$\dot{x} = ax + \bar u$$, where $$a \ge 0$$. If the drain is closed, $$a=0$$ and fixed points satisfy $$0=\bar u$$. If $$\bar u \ne 0$$, there are no solutions and therefore no fixed points&mdash;the water level grows forever. If $$\bar u = 0$$ there are infinitely many solutions&mdash;the water level stays constant so every $$x$$ is a fixed point.

Let's focus on the invertible case. Here, $$x^* = -A^{-1}B\bar{u}$$, so $$\bar{u}$$ offsets $$x^*$$ away from the origin. We can un-offset it by changing coordinates to $$\tilde{x} = x - x^*$$. In these coordinates the dynamics are


$$
\begin{align}
\dot{\tilde{x}} &= \dot{x} \\
&= Ax + B\bar{u} \\
&= A(\tilde{x} + x^*) + B\bar{u} \\
&= A(\tilde{x} - A^{-1}B\bar{u}) + B\bar{u} \\
&= A\tilde{x}
\end{align}
$$


Now $$\tilde{x}^*$$ is at the origin and dynamics are determined by $$A$$ alone. We'll work with this system and drop the tilde for convenience.

The general solution is


$$
x(t) = e^{At}x_0
$$


The behavior of this trajectory isn't immediately obvious, but if we diagonalize $$A$$ we can gain some insight. Assuming $$A$$ isn't defective we can factor it as $$A = V \Lambda V^{-1}$$ where $$\Lambda = \text{diag}(\lambda_1, \ldots, \lambda_n)$$. The dynamics become:


$$
\begin{align}
x(t) &= e^{V \Lambda V^{-1} t} x_0 \\
&= V e^{\Lambda t} V^{-1} x_0 \\
&= V \text{diag}(e^{\lambda_1 t}, \ldots, e^{\lambda_n t})  V^{-1} x_0
\end{align}
$$


So each component $$x_i(t)$$ is a linear combination of modes $$e^{\lambda_i t}$$ which can oscillate and grow or decay depending on where $$\lambda_i$$ sits in the complex plane:

* $$\operatorname{Re}(\lambda_i) < 0$$ implies mode $$i$$ decays exponentially; it's stable
* $$\operatorname{Re}(\lambda_i) > 0$$ implies mode $$i$$ grows exponentially; it's unstable
* $$\operatorname{Re}(\lambda_i) = 0$$ implies mode $$i$$ is bounded and oscillates; it's bounded

Whether or not a particular mode actually appears in $$x(t)$$ depends on if $$x_0$$ has a non-zero projection onto that mode's eigenvector. Specifically, if $$(V^{-1}x_0)_i = 0$$ then mode $$i$$ won't appear in $$x(t)$$. This allows stable trajectories to exist even when $$A$$ has unstable modes.

It's worth noting a couple eigenvalue properties here. For real matrices, complex eigenvalues always come in conjugate pairs: if $$a+bi$$ is an eigenvalue, then so is $$a-bi$$. The corrolaries to this are:

* If $$A$$ has odd dimension, at least one of its eigenvalues is real.
* The only way to "uncouple" a conjugate pair is for their imaginary part to be zero, otherwise their real parts have to be equal and their imaginary parts have to be opposite.

**Example**. The mass-spring-damper $$m\ddot{q} + c\dot{q} + kq=0$$ can be written as


$$
\dot x = \begin{pmatrix} 0 & 1 \\ -k/m & -c/m \end{pmatrix} x
$$


where $$x=(q,\dot{q})^T$$ and $$k,c,m>0$$. This system has $$\det A \neq 0$$, so $$A$$ is invertible with eigenvalues


$$
\,\lambda = \frac{-c \pm \sqrt{c^2 - 4mk}}{2m}\
$$


By inspection:

* Oscillations exist when $$c^2 - 4mk \lt 0$$.
* The oscillation frequency is $$\sqrt{4mk - c^2}/2m$$.
* Trajectories decay to the origin at a rate of $$c/2m$$, so the system is stable.

If the same system didn't have a spring, $$k=0$$, $$\det A = 0$$, $$A$$ is non-invertible, and every state having $$\dot q = 0$$ (zero velocity) is a fixed point.

**Example**. Imagine two water tanks connected at their bottom by a pipe. The pipe allows water to flow between the tanks at a rate proportional to the difference in their water levels $$h_1$$ and $$h_2$$:


$$
\dot h_1 = -k(h_1 - h_2), \qquad \dot h_2 = k(h_1 - h_2)
$$


Let $$x=(h_1, h_2)^T$$ then


$$
A = \begin{pmatrix} -k & k \\ k & -k \end{pmatrix}, \qquad \det A = 0
$$


This system is non-invertible; every state having $$h_1 = h_2$$ is a fixed point. We can make $$A$$ invertible by punching a hole in the bottom of tank $$2$$, causing it's dynamics to become $$\dot h_2 = k(h_1 - h_2) - rh_2$$. Now


$$
A = \begin{pmatrix} -k & k \\ k & -(k+r) \end{pmatrix}, \qquad \det A \ne 0
$$


The eigenvalues are 


$$
\lambda = \frac{-(2k+r) \pm \sqrt{4k^2 + r^2}}{2}
$$


These eigenvalues are always real and negative, so the system is stable and doesn't oscillate.

### Controllability

Controllability asks whether a control---any control---can move the state between two arbitrary points. This is an important question because if we're going to design controls it would be nice to know ahead of time what they can inherently do. Note that controllability is a yes/no question about what the system allows, not a question about the limitations of a particular control and not about finding a particular control. Controllability a control-agnostic property of $$(A,B)$$.

A system is controllable when the **controllability matrix** $$\mathcal{C} = \begin{bmatrix} B & AB & \cdots & A^{n-1}B \end{bmatrix}$$ is full row-rank:


$$
\text{rank}(\mathcal{C}) = n \implies (A,B)\text{ controllable}
$$


This is called the **rank test**. To get some intuition for where this comes from, it's convenient to look at the discrete system


$$
x_{k+1} = Ax_k + B u_k
$$


Starting from $$x_0$$


$$
x_1 = Ax_0 + Bu_0 \\
x_2 = A^2x_0 + ABu_0 + Bu_1 \\
... \\
x_k = A^kx_0 + \begin{bmatrix} B & AB & \cdots & A^{k-1}B \end{bmatrix} \begin{bmatrix} u_{k-1} \\ u_{k-2} \\ \vdots \\ u_0 \end{bmatrix} = A^kx_0 + \mathcal{C}_k\,\mathbf{u}\\
$$


So if $$x_f - A^kx_0= \mathcal{C}_k\,\mathbf{u}$$ has a solution $$\mathbf{u}$$ for every $$(x_0, x_f)$$, the system is controllable. But $$x_f - A^kx_0$$ is just a vector in $$\mathbb{R}^n$$, so if $$\operatorname{range}(\mathcal{C}) = \mathbb{R}^n$$ then the solution exists, and this is precisely the case when $$\mathcal{C}$$ is full row-rank.

The question now is how many steps $$k$$ do we need to take? Imagine taking $$k=n+1$$ steps. This gives $$\mathcal{C}_{n+1} = \begin{bmatrix} B & AB & \cdots & A^{n}B \end{bmatrix}$$. From the Cayley–Hamilton theorem $$A^n = \sum_{i=0}^{n-1}a_iA^i$$ for coefficients $$a_i$$, so the block $$A^nB$$ can be written as a linear combination of lower-power blocks up to $$A^{n-1}B$$. If we take another step to $$k=n+2$$ there will be a block $$A^{n+1}B$$ which can also be written as a linear combination up to $$A^{n-1}B$$. By induction, this is true for $$k>n$$, meaning no new linearly independent columns are added to $$\mathcal{C}_k$$ after $$k=n$$, thus $$\rank(\mathcal{C}_{k>n}) = \rank(\mathcal{C}_{n})$$ and the maximum number of steps needed is $$n$$.

The continuous case has a more involved derivation that I'm going to exclude for the sake of keeping these notes reasonably short, but at a high level the approach is similar to the discrete case and the result is the same.

**Example.** Consider the position-velocity system $$p_{k+1} = p_k + v_k$$, $$v_{k+1} = v_k +u_k$$. In matrix form,


$$
x_{k+1} = \underbrace{\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}}_{A} x_k + \underbrace{\begin{bmatrix} 0 \\ 1 \end{bmatrix}}_{B} u_k,
\qquad x_k = \begin{bmatrix} p_k \\ v_k \end{bmatrix}
$$


The $$\mathcal{C}$$ matrix is


$$
\begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}
$$


which is full rank, so the system is controllable. If the control acts on position instead of velocity, $$B=[1\ \ 0]^T$$ and the system becomes uncontrollable because velocity only reaches its initial condition. The $$\mathcal{C}$$ matrix is


$$
\begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}
$$


which is not full-rank.

### Observability

Observability asks if $$x$$ can be uniquely determined from a history of $$y$$ and $$u$$. This question comes up because we can imagine cases where the state isn't fully observable, perhaps due to a property of $$C$$ which causes it to hide information. 



---

## Nonlinear Systems

Returning to the nonlinear system


$$
\begin{align}
    \dot{x} &= f(x, u) \\
    y &= h(x)
\end{align}
$$


Non-linear systems generally can't be solved in closed form, but we can linearize them at a chosen operating point and then apply to tools from linear systems

In general, the linear approximation of a vector-valued function $$f(x)$$ near a point $$a$$ is given by


$$
f(x) \approx f(a) + J_f(a)\ (x-a)
$$


where $$J$$ is the Jacobian matrix having elements


$$
(J_f)_{ij} = \frac{\partial f_i}{\partial x_j}
$$


Applying this to the non-linear system transforms it into a linear one:


$$
\begin{align}
    \dot{x} &\approx f(x_0, u_0) + A\ (x - x_0) + B\ (u - u_0) \\
    y &\approx h(x_0) + C\ (x - x_0)
\end{align}
$$


where $$A$$, $$B$$ and $$C$$ are Jacobians evaluated at the operating point $$(x_0, u_0)$$:


$$
A_{ij} = \frac{\partial f_i}{\partial x_j}\bigg|_{(x_0, u_0)}, \qquad B_{ij} = \frac{\partial f_i}{\partial u_j}\bigg|_{(x_0, u_0)}, \qquad C_{ij} = \frac{\partial h_i}{\partial x_j}\bigg|_{x_0}
$$


This can also be written in terms of the deviations $$\delta x = x - x_0$$, $$\delta u = u - u_0$$, and $$\delta y = y - h(x_0)$$:


$$
\begin{align}
    \dot{\delta x} &\approx A\,\delta x + B\,\delta u + f(x_0, u_0) \\
    \delta y &\approx C\,\delta x
\end{align}
$$


---



$$u$$: the actual, time-varying control input applied to the system.
$$u_0$$: a fixed reference value, chosen for the linearization.
The deviations $$u - u_0$$ (and $$x - x_0$$) are what the linear approximation acts on — the approximation is accurate when these deviations are small.

How the operating point is chosen depends on the problem, but the most common choice is an equilibrium point where $$f(x_0, u_0) = 0$$, so the system would sit still if you applied $$u_0$$. At an equilibrium, the $$f(x_0, u_0)$$ term drops out and the linearization simplifies to $$\dot{x} \approx A(x - x_0) + B(u - u_0)$$.

Both are valid — it depends on the flavor of linearization:

1. Fixed operating point (single, constant): $$x_0$$ and $$u_0$$ are chosen once and don't change. Usually an equilibrium ($$f(x_0, u_0) = 0$$). Yields a time-invariant $$A, B$$. Good when the system stays near a single steady state (e.g. a plane in cruise).

2. Trajectory linearization (time-varying): $$x_0(t), u_0(t)$$ are a nominal trajectory — often something you're trying to track — satisfying $$\dot{x}_0 = f(x_0, u_0)$$. The Jacobians become $$A(t), B(t)$$, giving a linear time-varying (LTV) system. Used for tracking control along a planned trajectory (e.g. a rocket following a guidance path).

3. Repeated re-linearization (relevant to state estimation): $$x_0$$ is updated at each timestep to the current best estimate. This is the core idea of the Extended Kalman Filter — at every measurement you re-linearize $$f$$ and $$h$$ around your latest estimate, then apply the linear Kalman update. Not a smooth trajectory, but a sequence of "instantaneous" linearizations.

Given the document is titled State Estimation, #3 is probably where you're headed — the EKF is exactly "apply the linearization tools from this section, but redo it every step around the current estimate."
