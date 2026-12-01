# Cookie Cats A/B Test: Player Retention

## Question
Does moving the first gate from level 30 to level 40 change player retention?

## Data
Public Cookie Cats dataset, 90,189 players: https://www.kaggle.com/datasets/alhassanmohamed/cookie-cats

## Method
- Checked missing values, duplicate players and game-round outliers
- Chose Day-7 retention as the main measure
- Compared groups with two-proportion z-tests and 95% confidence intervals
- Built a Metabase dashboard using SQL


## Results
| Measure | gate_30 | gate_40 | Difference (points) | p-value |
|---|---|---|---|---|
| Day 1 | 44.82% | 44.23% | -0.59 | 0.0744 |
| Day 7 | 19.02% | 18.20% | -0.82 | 0.0016 |


![Dashboard](/dashboard/dashboard.png)


## Recommendation
Keep the first gate at level 30. Day-7 retention was significantly lower at level 40.
