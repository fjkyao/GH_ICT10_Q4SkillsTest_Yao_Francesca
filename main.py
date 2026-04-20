# Skills Test: Attendance Checker
from pyscript import display, document
import numpy as np
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)

import matplotlib.pyplot as plt

plt.figure()
plt.plot([0, 1], [0, 1])
plt.close()


wd = np.array(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'])
num = np.array([0, 2, 4, 6, 8])
sapphire_graph = plt.plot(wd, num)
plt.title('10 Sapphie\'s Weekly Attendance (Absences)')
plt.xlabel('Day')
plt.ylabel('Number of Absences')
plt.grid
plt.show()

att = np.array(document.getElementById("att").value)