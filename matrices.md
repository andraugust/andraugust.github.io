---
layout: default
title: "The Matrices"
home_title: "The Matrices"
date: 2026-11-01
description: "A living collection of matrix properties, because matrices are everywhere and it's nice having a look under the hood."
thumb: index_icons/matrix.png
publish: true
---

# The Matrices

<center><img src="matrix/banner.png"></center>
<br />

## Rank

The rank of a matrix is the number of linearly independent vectors it contains. For example,


$$
\begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{pmatrix}
$$


contains two linearly independent vectors---the first and second (the third equals twice the second minus the first)---so its rank is $$2$$. I'm not mentioning whether those vectors are columns or rows because _it doesn't matter_: row rank equals column rank. For matrices of shape $$m \times n$$, this implies that rank can't be more than the smaller dimension: $$\operatorname{rank}(A) \le \min(m,n)$$.

Geometrically, rank tells you the dimension of $$A$$'s image. For example, the $$3 \times3$$ matrix above maps vectors from $$\mathbb{R}^3$$ to $$\mathbb{R}^3$$, but because its rank is 2 inputs are sent to a 2-dimensional plane instead of being distributed through the full 3-dimensional codomain.

When a matrix is less than full rank we can actually figure out which points in the domain collapse to the same image. Pick an arbitrary $$x_0$$ and let $$y_0 = Ax_0$$. We want to find all points that map to $$y_0$$. We'll do this by taking advantage of $$A$$'s null space, defined as


$$
\operatorname{null}(A) = \{z : A(x+z) = Ax\}.
$$


Points in the null space are *ignored* by $$A$$. Adding them to any input gives the same output as not adding them. In other words, the null space contains all of the collapsing points. Clearly $$0$$ is always in $$\operatorname{null}(A)$$. If it's the only point then the null space is *trivial*. We really just care about *non-tivial* null spaces, so how do we determine if $$\operatorname{null}(A)$$ is non-trivial? By the rank-nullity theorem,


$$
\dim (\operatorname{null}(A)) = n -\operatorname{rank}(A)
$$


For example, the matrix above has null dimension 1, making it non-trivial (dim > 0). The null space is the line $$t\ (1\ -2\ 1)^\top$$, for $$t \in\mathbb{R}$$, so each point


$$
x_0 + t \begin{pmatrix} 1 \\ -2 \\ 1 \end{pmatrix}
$$


maps to the same place as $$x_0$$.

Intuitively, this spatial compression happens because $$Ax$$ is a linear combination of the matrix columns weighted by the components of $$x$$:


$$
y = \sum_{i=1}^n \mathbf{a}_ix_i
$$


where $$\mathbf{a}_i$$ are the columns of $$A$$. If some $$\mathbf{a}_i$$ can be written as a linear combination of the others, those redundant $$\mathbf{a}_i$$ add no new dimensions to the image.

## Inversion

Before talking about matrix inversion I want to talk about inversion in general and its relationship to different types of functions, it'll make the application to matrices much easier.

There are three types of functions: *injective*, *surjective* and *bijective*, distinguished by how they map inputs to outputs, as shown below.

<center><img src="matrix/function_types.png" width="90%"></center>

Functions have the concept of a **left inverse** and a **right inverse**. Left inverses recover inputs from outputs and right inverses recover outputs from inputs. Left looks like $$g(f(x))=x$$ and right looks like $$f(g(y))=y$$. The reason they're called "left" and "right"  has to do with where the inverting function $$g$$ appears in the composition.

* **Injectives Only Have Left Inverses**. The left inverse exists because each $$f(x)$$ came from exactly one $$x$$, so $$g$$ can send it back: $$g(f(x))=x$$. The right inverse, however, doesn't exist because some $$y$$ have no preimage under $$f$$, so those points can't be recovered, i.e. $$f(g(y)) \ne y$$. Note that the left inverse here *isn't unique* because $$g$$ can map the missed $$y$$ wherever it wants. As long as $$g$$ sends each $$f(x)$$ back to $$x$$ it's still considered a valid inverse. The example in the image has three left inverses (1 missed $$y$$ times 3 points of $$x$$).
* **Surjectives Only Have Right Inverses**. The right inverse exists because every $$y$$ has at least one preimage, so $$f(g(y))$$ recovers $$y$$. The left inverse doesn't exist because $$f$$ can have collisions, so after mapping $$x$$ to $$f(x)$$, $$g$$ has no way of knowing which $$x$$ to map back to. Note that right inverses also *aren't unique*. The collisions mean you have to pick a unique $$g$$ for each path back to $$x$$. The example in the image has two right inverses.
* **Bijectives Have Left and Right**. Bijective functions have no collisions or missed outputs, so they can recover $$x$$ from $$f(x)$$ and $$y$$ from $$g(y)$$.

Now apply this to matrices. 

Start with tall matrices (m > n). These are injective, they map $$n$$-dimensional points to an $$n$$-dimensional plane in $$m$$-dimensional space (spanned by $$A$$'s columns). Off that plane there's no a-priori "correct" place to return points to, which is why the left inverse isn't unique. To make it unique we have to define a constraint. The canonical constraint is the "minimum norm", which projects off-plane points to the nearest on-plane point so they then can be mapped back as usual.

To derive the left inverse, take an off-plane point $$b$$ and an on-plane point $$Ax$$. Observe that the vector between $$b$$ and the nearest $$Ax$$ is perpendicular to the plane, and the plane is spanned by $$A$$'s columns, so


$$
\begin{align}
&A^\top(b - Ax) = 0 \\
&\implies A^\top A\,x = A^\top \,b \\
&\implies x = (A^\top A)^{-1} A^\top \,b
&\end{align}
$$


Therefore the left inverse is $$L = (A^\top A)^{-1} A^\top$$, it's called the Moore-Penrose pseudoinverse, denoted $$A^+$$.

For wide matrices (m < n) the derivation is similar, but the role of the domain and co-domain are swapped. The results are summed up in the table below.

| Shape          | Type       | Inverse                      |
| -------------- | ---------- | ---------------------------- |
| Tall (m > n)   | Injective | $$L = (A^\top A)^{-1} A^\top$$ |
| Wide (m < n)   | Surjective | $$R = A^\top (AA^\top)^{-1}$$  |
| Square (m = n) | Bijective | $$L = R = A^{-1}$$             |

Note that square matrices have $$L=R$$ because


$$
L = LI = L(AR) = (LA)R=R.
$$


These results apply to *full rank* matrices. If a matrix isn't full rank it can still have a pseudoinverse. For example,


$$
A = \begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{pmatrix}
$$


isn't full rank but it has the pseudoinverse


$$
A^+ = \frac{1}{36}\begin{pmatrix} -23 & -6 & 11 \\ -2 & 0 & 2 \\ 19 & 6 & -7 \end{pmatrix}
$$


$$A^+A$$ looks nothing like an identity:


$$
A^+A = \frac{1}{6}\begin{pmatrix} 5 & 2 & -1 \\ 2 & 2 & 2 \\ -1 & 2 & 5 \end{pmatrix}
$$


so how does $$A^+$$ act like an inverse? Consider a point $$x$$ having $$x^\top z=0$$ for all $$z \in \operatorname{null}(A)$$. Such an $$x$$ has no component in $$A$$'s null space, so it doesn't *realize* $$A$$'s rank-deficiency. We therefore expect $$A^+$$ to act exactly like an inverse on these points. For example, $$x=(1,1,1)^\top$$ satisfies $$x^\top (1,-2,1)^\top = 0$$, and indeed $$A^+ Ax = x$$.

Now consider a point that *does* have a component in $$\operatorname{null}(A)$$, such as $$(1,0,0)^\top$$,


$$
A^+ A \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix} = \frac{1}{6}\begin{pmatrix} 5 \\ 2 \\ -1 \end{pmatrix} \ne \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}
$$


The original point isn't recovered, as expected. Instead, we get it back with its projection onto $$z$$ *removed*:


$$
x - \frac{x^\top z}{v^\top z}\,z = \frac{1}{6}\begin{pmatrix} 5 \\ 2 \\ -1 \end{pmatrix} = A^+ Ax
$$


So $$A^+$$ does its best to recover $$x$$ despite $$A$$ throwing information away.

## Diagonalization

In general, square matrices rotate and scale their inputs, but some special directions only get scaled:


$$
Av = \lambda v
$$


These directions $$v$$ are called *eigenvectors* and each one has an associated *eigenvalue* $$\lambda$$. To find $$\{(v_i,\lambda_i)\}$$ we start by writing $$(A-\lambda I)v = 0$$. This shows us that $$A-\lambda I$$ maps multiple inputs to the same output, namely $$v \mapsto 0$$ and $$0 \mapsto 0$$, so $$A- \lambda I$$ is singular, and singular matrices have $$\det=0$$:


$$
\det(A-\lambda I) = 0
$$


This is a polynomial of order $$n$$ in $$\lambda$$, which we solve to get the eigenvalues. This equation is called the **characteristic polynomial**. After solving it we get eigenvectors plugging eeach $$\lambda_i$$ into $$Av = \lambda v$$ and solving for $$v_i$$.

Stacking the eigenvectors into columns of a matrix $$V$$ and the eigenvalues into a diagonal matrix $$\Lambda$$ allows us to write $$AV = V\Lambda$$, or


$$
A = V \Lambda V^{-1}
$$


This is the diagonalization of $$A$$. It's useful for calculating powers of $$A$$ because $$A^n = V \Lambda^n V^{-1}$$. Similarly, functions of $$A$$ become easy to calculate because (as long as the function is analytic) $$f(A)$$ can be represented by a power series, and applying the power formula to each term in the series gives $$f(A) = Vf(\Lambda)V^{-1}$$.

Not all matrices can be diagonalized. For example, consider


$$
\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}
$$


This matrix has characteristic equation $$(1-\lambda)^2=0$$, so its eigenvalue is $$1$$ and the corresponding eigenvector is $$(1,0)^\top$$. We need two eigenvectors to build $$V$$, so this matrix isn't diagonalizable. This result suggests that $$<n \,\text{eigenvalues} \implies <n \,\text{eigenvectors} \implies \text{not diagonalizable}$$, but that's not true in general. For example, consider


$$
\begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}
$$


Its characteristic equation is $$-(\lambda - 4)(\lambda - 1)^2 = 0$$. There are two eigenvalues, 4 and 1, suggesting we'll end up with a deficient number of eigenvectors, but let's see what happens. For $$\lambda=4$$ we get one eigenvector $$(1,1,1)^\top$$. For $$\lambda=1$$ we actually get two:


$$
\begin{align*}
A - 1I &= \begin{pmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{pmatrix} \\[4pt]
(A - I)v = 0
  &\implies \begin{pmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{pmatrix}
            \begin{pmatrix} v_1 \\ v_2 \\ v_3 \end{pmatrix}
          = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix} \\[4pt]
  &\implies v_1 + v_2 + v_3 = 0 \\
  &\implies v = \begin{pmatrix} -v_2-v_3 \\ v_2 \\ v_3 \end{pmatrix} \\
  &\implies v = v_2 \begin{pmatrix} -1 \\ 1 \\ 0 \end{pmatrix} + v_3 \begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix} \\[4pt]
\end{align*}
$$


So there are three eigenvectors altogether and the matrix is diagonalizable.

These examples demonstrate a general counting rule to determine diagonalizability:

* *Algabraic multiplicity*: the number of times $$\lambda_i$$ has a root in the characteristic polynomial, equal to the power of the (fully-factored) polynomial term. For example, in $$(\lambda - 4)(\lambda - 1)^2$$ 1 has algabraic multiplicity 2 and 4 has algabraic multiplicity 1.

* *Geometric multiplicity*: the number of linearly independent eigenvectors, given by 


$$
n - \operatorname{rank}(A-\lambda_i I)
$$


A matrix is diagonalizable exactly when these two are equal for every eigenvalue. Any $$\lambda$$ with algabraic multiplicity 1 automatically passes, so only those of higher order need checking.

When a matrix isn't diagonalizable the next closest thing is a block diagonalization called **Jordan form**. By "next closest" I mean in the sense that it transforms into a space that decouples variables *as much as possible*. When a matrix is diagonalizable the eigenspace fully decouples variables. That's why $$\Lambda$$ is diagonal. Undecoupleable variables---the ones missing some eigenvectors---end up with upper diagonal blocks containing 1s that couple them to as few other variables as possible.







{% include disqus.html %}
