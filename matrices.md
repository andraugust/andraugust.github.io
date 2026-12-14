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


contains two linearly independent vectors - the first and second (the third equals twice the second minus the first) - so its rank is $$2$$. I'm not mentioning whether those vectors are columns or rows because _it doesn't matter_: row rank equals column rank. For matrices of shape $$m \times n$$, this implies that rank can't be more than the smaller dimension: $$\operatorname{rank}(A) \le \min(m,n)$$.

Geometrically, rank tells you the dimension of $$A$$'s image. For example, the $$3 \times3$$ matrix above maps vectors from $$\mathbb{R}^3$$ to $$\mathbb{R}^3$$, but because its rank is 2 inputs are sent to a 2-dimensional plane instead of being distributed through the full 3-dimensional codomain.

When a matrix is less than full rank we can actually figure out which points in the domain collapse to the same image. Pick an arbitrary $$x_0$$ and let $$y_0 = Ax_0$$. We want to find all points that map to $$y_0$$. We'll do this by taking advantage of $$A$$'s null space, which is defined as


$$
\operatorname{null}(A) = \{z : A(x+z) = Ax\}.
$$


In other words, adding null points doesn't do anything to the output. Clearly $$0$$ is always a null point, and if it's the only point the null space is *trivial*. But what we really care about are *non-tivial* null spaces, so how do we determine if that's the case? By the rank-nullity theorem, 


$$
\dim (\operatorname{null}(A)) = n -\operatorname{rank}(A)
$$


For example, the matrix above has null dimension 1, so it's non-trivial and each point on that dimension is invisible to $$A$$, so $$z$$'s "portion" of the domain gets ignored and the corresponding part of the codomain is left empy.

The null space of the matrix above is on the line $$t\ (1\ -2\ 1)^\top$$, for $$t \in\mathbb{R}$$. So each point


$$
x_0 + t \begin{pmatrix} 1 \\ -2 \\ 1 \end{pmatrix}
$$


maps to the same place as $$x_0$$.

Intuitively, this spatial compression happens because $$Ax$$ is a linear combination of the matrix columns weighted by the components of $$x$$:


$$
y = \sum_{i=1}^n \mathbf{a}_ix_i
$$


where $$\mathbf{a}_i$$ are the columns of $$A$$. If some $$\mathbf{a}_i$$ can be written in terms of the others, those redundant $$\mathbf{a}_i$$ add no new dimensions to the image.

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


so how does $$A^+$$ act like an inverse? Consider a point $$x$$ having $$x^\top v=0$$ for all $$v \in \operatorname{null}(A)$$. Such an $$x$$ has no component in $$A$$'s null space, so it doesn't realize $$A$$'s rank-deficiency. We therefore expect $$A^+$$ to act exactly like an inverse on these points. For example, $$x=(1,1,1)^\top$$ satisfies $$x^\top (1,-2,1)^\top = 0$$, and indeed $$A^+ Ax = x$$.

Now consider a point that *does* have a component in $$\operatorname{null}(A)$$, such as $$(1,0,0)^\top$$,


$$
A^+ A \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix} = \frac{1}{6}\begin{pmatrix} 5 \\ 2 \\ -1 \end{pmatrix} \ne \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}
$$


The original point isn't recovered, as expected. Instead, we get it back with its projection onto $$v$$ *removed*:


$$
x - \frac{x^\top v}{v^\top v}\,v = \frac{1}{6}\begin{pmatrix} 5 \\ 2 \\ -1 \end{pmatrix} = A^+ Ax
$$


So $$A^+$$ does the best it can to recover $$x$$ despite $$A$$ throwing information away.



## Diagonalization



{% include disqus.html %}
