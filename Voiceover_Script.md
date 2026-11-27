# Linear Transformations — narration
Hartejsingh Sandhu | E25B070723

## 0:00–0:30 — Opening and hook
When most people hear linear algebra, they think of grids of numbers. But matrices can also describe movement. Watch this coordinate grid stretch horizontally, stretch vertically, shear and rotate. Each point moves in a coordinated way, while the origin remains fixed. Today we will explore the geometry behind these movements.

## 0:30–1:00 — Input and output
A transformation takes an input vector and returns an output vector. Our goal is to understand how matrices move vectors and scale area. Here the yellow arrow represents a vector from the origin. A shear adds a multiple of the vertical coordinate to the horizontal coordinate. Applying the same rule to every point changes the entire grid.

## 1:00–1:35 — Linearity
Not every transformation is linear. On the left, the grid curves; on the right, it shears. Formally, T maps two-dimensional real vectors to two-dimensional real vectors. For any vectors u and v, T of u plus v equals T of u plus T of v. For any scalar c, T of c times u equals c times T of u. These are additivity and homogeneity. They imply that the zero vector stays fixed. Straight, evenly spaced grid lines provide a visual clue, although a singular linear transformation can collapse them.

## 1:35–2:05 — Basis vectors
The green arrow is i-hat, one unit right. The red arrow is j-hat, one unit up. These are the standard basis vectors. Our yellow vector v has coordinates two, one. We construct it by taking two copies of i-hat and one copy of j-hat. Every vector in the plane can be expressed using these two basis vectors.

## 2:05–2:35 — Following the basis
Watch the basis vectors move. The green vector lands at two, one, and the red vector lands at minus one, one. The entire grid follows them. Because of linearity, our yellow vector remains twice the transformed green vector plus the transformed red vector. Knowing where the two basis vectors land determines the whole transformation.

## 2:35–3:15 — Matrix and worked example
We put the transformed green vector in the first column of matrix A and the transformed red vector in the second column. To transform v, multiply A by v. Since v is two, one, take twice the first column plus once the second column. The first coordinate is four minus one, and the second coordinate is two plus one. Both equal three. The resulting vector is three, three. This is exactly where the yellow arrow lands on the transformed grid.

## 3:15–3:50 — Rotation, shear, scaling
Different matrices produce different geometric effects. A ninety-degree counterclockwise rotation sends the positive horizontal direction upward. A horizontal shear adds zero point eight times y to x while leaving y unchanged. Uniform scaling by one point five multiplies both coordinates by the same factor. These movements all preserve the origin and satisfy the two linearity conditions.

## 3:50–4:20 — Determinant
The gold unit square starts with area one. For our matrix A, the determinant is two times one minus negative one times one, which equals three. The transformed parallelogram has area three. The absolute determinant gives the area scaling factor, while its sign describes orientation when nonzero. A zero determinant means the transformation collapses space into a lower dimension, as shown by this line.

## 4:20–4:50 — Composition
First rotate the grid using R, then shear it using S. The result is S times R, because matrix multiplication applies the rightmost transformation first. We can rewind and apply the combined matrix directly. The final geometry is the same. This lets us express multiple transformations using one matrix.

## 4:50–end — Applications, recap and credits
Computer graphics use matrices to rotate three-dimensional objects. Robotics uses coordinate transformations to describe motion. Neural networks use linear layers together with nonlinear operations. Remember three things: linearity preserves addition and scalar multiplication, matrix columns tell us where basis vectors land, and the absolute determinant measures area scaling. Thank you for watching.

Allow the closing credits to remain visible without narration. Record against the rendered preview; section boundaries can shift slightly if animation durations overrun their targets.
