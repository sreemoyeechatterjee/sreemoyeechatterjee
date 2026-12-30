<p align="center">
  <img src="./assets/banner.png" width="100%" alt="Sreemoyee Chatterjee — Computer Science / Research, with an eight-petal Bengali alpana">
</p>

<h3 align="center">নমস্কার, আমি শ্রীময়ী!</h3>

<p align="center">
  I’m Sreemoyee Chatterjee, an M.Tech student at RCCIIT.<br>
  I’m interested in how machine learning models recognize the same pattern from different angles.
</p>

<p align="center">
  <a href="https://github.com/sreemoyeechatterjee?tab=repositories">Repositories</a> &nbsp; ✧ &nbsp;
  <a href="https://github.com/sreemoyeechatterjee/sreemoyeechatterjee/blob/main/research/symmetry.py">Python experiment</a>
</p>

<p align="center">
  <img src="./assets/alpana.svg" width="270" alt="Eight petals drawn at 45-degree intervals">
</p>

## Education

<p><strong>M.Tech · Machine Learning and Artificial Intelligence</strong><br>
RCC Institute of Information Technology (RCCIIT)<br>
<em>2025–present · Expected graduation in 2027</em></p>

<p><strong>B.Tech</strong><br>
MCKV Institute of Technology<br>
<em>2021–2025 · Completed</em></p>

## Technical skills

<p><strong>Programming languages</strong> · Python, C, C++, JavaScript<br>
<strong>Web technologies</strong> · HTML, CSS<br>
<strong>Data analysis and machine learning</strong> · NumPy, pandas, scikit-learn</p>

## Pattern recognition in Bengali alpana

The eight petals in my banner inspired a question. **If you rotate a flower, can a classifier still count its petals?**

This experiment uses simplified shapes with four, six or eight petals. A nearest-centroid classifier learns the average pattern for each class from 300 synthetic examples. It then classifies the same 180 unseen shapes twice, before and after random rotations.

| Input to the classifier | Before rotation | After rotation |
| :--- | ---: | ---: |
| Distances from the centre | 180/180 | 87/180 |
| Fourier magnitudes | 180/180 | 180/180 |

Rotation shifts where each petal appears. Fourier magnitudes preserve how often the pattern repeats around the centre. That distinction explains why the second approach stayed accurate in this controlled test.

**Research question** · Would the same approach work on hand-drawn alpana with uneven spacing or a missing petal? The experiment uses generated outlines only. Photographs and hand-drawn designs remain untested.

<details>
<summary>Reproduce the results with Python and NumPy</summary>

From the repository root, run the following commands in a Python environment.

```bash
python -m pip install numpy==2.3.5
python research/symmetry.py
```

The script uses seed 42. Each outline has 120 sampled distances. The rotation test shifts the starting point in steps of 3°. Change the seed in the final call to explore a different sample.

</details>

## Creative coding

The divider above uses eight copies of one petal. A short Python Turtle loop shows how changing just one angle changes the design.

<details>
<summary>Draw the alpana in Python</summary>

Try a 45° turn, then a 90° turn. Keep the loop at eight repetitions.

```python
import turtle as pen

pen.color("#ab404d", "#fce2e6")
pen.speed(0)
turn = 45

for _ in range(8):
    pen.begin_fill()
    for side in range(2):
        pen.circle(70, 60)
        pen.left(120)
    pen.end_fill()
    pen.left(turn)

pen.hideturtle()
pen.done()
```

Run this in desktop Python with Turtle. At 45°, the loop draws eight petals. At 90°, it draws four petals twice because the pen returns to its original direction after four turns.

</details>

<p align="center"><em>আলপনার একেকটি পাপড়ি, কোডের একেকটি পাক।</em></p>
