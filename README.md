# Student Score Analysis with Python

## Project Overview
This project demonstrates how Python can be used to analyze student scores and generate
remarks, grades, and rewards based on predefined business rules.

## Dataset
The dataset consists of imaginery student scores stored in a Python list.

## Business Logic
- Students with scores above 50 are marked as **Pass**, otherwise **Fail**
- Grades are assigned as follows:
  - A: Score > 80
  - B: Score > 70
  - C: Score > 60
  - D: Score ≤ 60
- Students with Grade A receive a **Gift Voucher**
- Other students receive a **Result Slip**

## Tools Used
- Python
- Pandas
- NumPy

## Code Implementation
```python
import pandas as pd
import numpy as np

Score = [65, 40, 32, 54, 78, 90, 88, 45, 23, 67]

data = pd.DataFrame(Score, columns=['Score'])

data['Remark'] = np.where(data['Score'] > 50, 'Pass', 'Fail')

data['Grade'] = np.where(data['Score'] > 80, 'A',
                    np.where(data['Score'] > 70, 'B',
                        np.where(data['Score'] > 60, 'C', 'D')))

data['Reward'] = np.where(data['Grade'] == 'A', 'Gift Voucher', 'Result slip')

print(data)
