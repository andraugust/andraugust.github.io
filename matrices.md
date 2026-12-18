---
layout: default
title: "The Matrices"
home_title: "The Matrices"
date: 2026-11-01
description: "A growing collection of matrix properties, because matrices are everywhere and it's nice knowing what's under their hood."
thumb: index_icons/matrix.png
publish: true
---

# The Matrices

<center><img src="matrix/banner.png"></center>

* TOC
{:toc}

<br />

## Rank

The rank of a matrix is the number of linearly independent vectors it contains. For example,


$$
\begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{pmatrix}
$$


contains two linearly independent vectors---the first and second (the third equals twice the second minus the first)---so its rank is $$2$$. I didn't mention whether those vectors are columns or rows because _it doesn't matter_: row rank equals column rank. For matrices of shape $$m \times n$$, this implies that rank can't be more than the smaller dimension: $$\operatorname{rank}(A) \le \min(m,n)$$.

Geometrically, rank tells you the dimension of $$A$$'s image. For example, the $$3 \times3$$ matrix above maps vectors from $$\mathbb{R}^3$$ to $$\mathbb{R}^3$$, but because its rank is $$2$$ inputs are sent to a 2-dimensional plane instead of the full 3-dimensional codomain.

When a matrix is less than full rank we can actually figure out which points in the domain collapse to the same image. Pick an arbitrary $$x_0$$ and let $$y_0 = Ax_0$$. We want to find all points that map to $$y_0$$. This is done by taking advantage of $$A$$'s null space, defined as


$$
\operatorname{null}(A) = \{z : A(x+z) = Ax\}.
$$


Points in the null space are *ignored* by $$A$$. Adding them to any input gives you same output as the input alone. In other words, the null space contains all of the collapsing points. Clearly $$0$$ is always in $$\operatorname{null}(A)$$. If it's the only point then the null space is *trivial*. We really just care about *non-tivial* null spaces, so how do we determine if $$\operatorname{null}(A)$$ is non-trivial? By the rank-nullity theorem,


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

Linear maps are basis-independent---they send the same input vectors to the same output vectors regardless of which basis is used. But the way the map is *represented*, i.e., the numbers in the matrix, generally changes with basis, as does the representation of the vectors themselves.

For example, consider


$$
A = \begin{pmatrix}2&1\\1&2\end{pmatrix}
$$


Its own basis is the usual one


$$
e_1 = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \qquad e_2 = \begin{pmatrix} 0 \\ 1 \end{pmatrix}
$$


Now suppose we want to use a different basis that's represented in the current basis as


$$
e_1' = \begin{pmatrix} -1 \\ 2 \end{pmatrix}, \qquad e_2' = \begin{pmatrix} 1 \\ -1 \end{pmatrix}
$$


What does $$A$$ look like in the new basis? To find out, observe that an arbitrary vector $$u$$ is still the same vector no matter which basis we use:


$$
\begin{align*}
u &= x_1 e_1 + x_2 e_2 = x'_1 e'_1 + x'_2 e'_2 \\
\implies x &= \begin{pmatrix} e'_1 & e'_2 \end{pmatrix} x' \\
&= E\,x'
\end{align*}
$$


To find the representation of $$A$$ in the new basis we do


$$
\begin{align*}
Ax &= y \\
\implies AEx' &= Ey' \\
\implies \underbrace{E^{-1}AE}_{A'}\,x' &= y'
\end{align*}
$$


The example matrix above turns into


$$
A' = \begin{pmatrix} 3 & 0 \\ 3 & 1 \end{pmatrix}
$$


So two matrices can look different on the surface but actually implement the same map. This raises two interesting questions:

1. Do there exist bases where a matrix is diagonal? If yes, it would greatly simplify calculations because diagonal matrices decouple variables.
2. Given two matrices in different bases, can we determine if they represent the same map? In other words, are the matrices *similar*.

These seemingly unrelated questions turn out to have a related answer. I'll start with the first one because it's relatively easy: to diagonalize we change $$A'$$ to a diagonal matrix $$\Lambda$$ and solve for the corresponding basis transformation $$V$$. This gives us


$$
AV = V\Lambda
$$


or


$$
Av_i = \lambda_i v
$$


where $$v_i$$ are the columns of $$V$$ called **eigenvectors**, and $$\lambda_i$$ are the diagonal elements of $$\Lambda$$ called **eigenvalues**. To find $$\{(v_i,\lambda_i)\}$$ we start by writing $$(A-\lambda I)v = 0$$. This shows us that $$A-\lambda I$$ maps multiple inputs to the same output, namely $$v \mapsto 0$$ and $$0 \mapsto 0$$, so $$A- \lambda I$$ is singular and singular matrices have $$\det=0$$ so we can write


$$
\det(A-\lambda I) = 0
$$


This is a polynomial of order $$n$$ in $$\lambda$$ called the **characteristic polynomial**, it's what we use to solve for the eigenvalues. After solving for the eigenvalues, we plug each $$\lambda_i$$ into $$Av_i = \lambda_i v$$ and solving for $$v_i$$. When we're done we can write


$$
A = V \Lambda V^{-1}
$$


This is the diagonalization of $$A$$. It's useful for calculating powers because $$A^n = V \Lambda^n V^{-1}$$. Similarly, functions of $$A$$ are easy to calculate in this form because (as long as the function is analytic) $$f(A)$$ can be represented by a power series, and applying the power formula to each term in the series gives $$f(A) = Vf(\Lambda)V^{-1}$$.

Not all matrices can be diagonalized, however. For example, consider


$$
\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}
$$


This matrix has characteristic polynomial $$(1-\lambda)^2=0$$, so its eigenvalue is $$1$$ and the corresponding eigenvector is $$(1,0)^\top$$. We need two eigenvectors to build $$V$$, so it's not diagonalizable. This result suggests that $$<n \,\text{eigenvalues} \implies <n \,\text{eigenvectors} \implies \text{not diagonalizable}$$, but that's not true in general. For example, consider


$$
\begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}
$$


Its characteristic polynomial is $$(\lambda - 4)(\lambda - 1)^2 = 0$$. There are two eigenvalues, 4 and 1, suggesting we'll end up with a deficient number of eigenvectors, but let's see what happens. For $$\lambda=4$$ we get one eigenvector $$(1,1,1)^\top$$. For $$\lambda=1$$ we actually get two:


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

These examples demonstrate a general counting algorithm for determining diagonalizability:

1. Count the **algabraic multiplicity** $$\alpha$$ of each eigenvalue. Algabraic multiplicity is the number of times $$\lambda_i$$ has a root in the characteristic polynomial. For example, in $$(\lambda - 4)(\lambda - 1)^2$$, $$\alpha_{\lambda=1}=2$$ and $$\alpha_{\lambda=4}=1$$.
2. Count the **geometric multiplicity** $$g$$ of each eigenvalue. Geometric multiplicity is the number of linearly independent eigenvectors an eigenvalue has:


$$
g_i = n - \operatorname{rank}(A-\lambda_i I)
$$


3. If $$\alpha_i=g_i$$ for all $$i$$, the matrix is diagonalizable. Note that any $$\lambda$$ with $$\alpha=1$$ automatically passes, so only those of higher order need checking. If $$g_i<\alpha_i$$, the corresponding eigenvalue is said to be *deficient*.

When a matrix isn't diagonalizable the next closest thing is **Jordan form**. By "next closest" I mean it transforms vectors into a space where variables are decoupled *as much as possible*. Instead of getting a matrix like $$\Lambda$$ that's fully diagonal, we get a Jordan matrix $$J$$ that has blocks on the diagonal wherever variables aren't decoupleable.

Here's an example. Consider


$$
A = \begin{pmatrix} 2 & 1 & 0 \\ -1 & 2 & 1 \\ -1 & 1 & 3 \end{pmatrix}
$$


The characteristic polynomial is $$(2-\lambda)^2(\lambda-3)$$. The $$\lambda=3$$ eigenvalue is straightforward because it doesn't repeat. Its eigenvector is


$$
v_{\lambda=3} = \begin{pmatrix} 1 \\ 1 \\ 2 \end{pmatrix}
$$


The $$\lambda=2$$ eigenvalue repeats and is deficient because it only has one eigenvector:


$$
v_{\lambda=2} = \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}
$$


To make up for the deficiency, we define the second **generalized eigenvector** as the one that maps to the first:


$$
(A-2I)v'_{\lambda=2} = v_{\lambda=2}
$$


The result is


$$
v'_{\lambda=2} = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}
$$


and the Jordan form is


$$
A = VJV^{-1}, \qquad V = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 0 & 2 \end{pmatrix}, \qquad J = \left(\begin{array}{cc|c} 2 & 1 & 0 \\ 0 & 2 & 0 \\ \hline 0 & 0 & 3 \end{array}\right)
$$


In this transformed space we see that the first two variables are coupled while the third is independent.

For higher order deficiencies we have to find a chain of generalized eigenvectors:


$$
\begin{align*}
(A-\lambda I)v_1 &= 0 \\
(A-\lambda I)v_2 &= v_1 \\
(A-\lambda I)v_3 &= v_2 \\
\cdots
\end{align*}
$$


or


$$
(A-\lambda I)^k \,v_k = 0
$$


The $$v_k$$ stack into $$V$$ as they do for fully diagonal matrices, and the eigenvalues become $$k \times k$$ blocks in $$J$$ that look like


$$
J_k(\lambda) = \begin{pmatrix}
\lambda & 1 & 0 & \cdots & 0 \\
0 & \lambda & 1 & \cdots & 0 \\
\vdots & & \ddots & \ddots & \vdots \\
0 & \cdots & 0 & \lambda & 1 \\
0 & \cdots & 0 & 0 & \lambda
\end{pmatrix}
$$


Jordan form is useful because it facilitates calculations much like $$\Lambda$$ does, but it also allows us to answer the question posed earlier: *Can we determine if two matrices are similar?*

If we have the basis transformation $$E$$, the answer is easy, just check if $$A = EBE^{-1}$$. If we don't have $$E$$ the question becomes, does one exist such that $$A=EBE^{-1}$$? The trick to answering this is to represent $$A$$ and $$B$$ in a common form and see if they're the same there---the Jordan basis works for this. If $$A$$ and $$B$$ have the same $$J$$, they're similar.



{% include disqus.html %}
