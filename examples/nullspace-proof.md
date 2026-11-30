# Why is the null space the orthogonal complement of the row space?

Let $A\in\mathbb R^{m\times n}$, and let $r_i\in\mathbb R^n$ be the transpose of row $i$. The columns of $A^{\mathsf T}$ are $r_1,\ldots,r_m$, so their span is the row space of $A$.

**Read the matrix product row by row.** The $i$th component of $Ax$ is $r_i\cdot x$. Therefore

$$
x\in\operatorname{Null}(A)
\iff Ax=0
\iff r_i\cdot x=0\quad\text{for every }i.
$$

**From the rows to their span.** Suppose $Ax=0$. For any $y\in\operatorname{Col}(A^{\mathsf T})$, choose real coefficients $c_i$ such that $y=\sum_i c_i r_i$. By linearity of the dot product,

$$
x\cdot y
=x\cdot\left(\sum_i c_i r_i\right)
=\sum_i c_i(x\cdot r_i)
=0.
$$

This holds for every $y$ in the row space, so $x\in\operatorname{Col}(A^{\mathsf T})^\perp$.

**Conversely.** Suppose $x\in\operatorname{Col}(A^{\mathsf T})^\perp$. Since each $r_i$ belongs to the row space, $x\cdot r_i=0$ for every $i$. Every component of $Ax$ is zero, hence $x\in\operatorname{Null}(A)$. The two inclusions give

$$
\boxed{\operatorname{Null}(A)=\operatorname{Col}(A^{\mathsf T})^\perp}.
$$

**The example in the video.** The rows $(1,0,0)$ and $(1,1,0)$ span the $xy$-plane. The equation $Ax=0$ gives $x_1=0$ and $x_1+x_2=0$, so $x_1=x_2=0$ and $x_3$ is free. The null space is the $z$-axis. The general proof also covers dependent rows and zero rows.
