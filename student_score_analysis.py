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