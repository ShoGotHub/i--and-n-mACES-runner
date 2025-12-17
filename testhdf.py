import functions as fn
from datetime import datetime
import numpy as np


filename = 'maces_test.h5'
subgr_name = 'amb_1/R_cal/n2'
meta_desc = ['ccdT_C', 'tecI_A', 'tecV_V']


for i in range(5):
    current_time = str(datetime.now())
    spectrum_line = np.random.random(1044) + 28000
    metadata = [np.random.random(), np.random.random(), np.random.random()]

    fn.save_hdf(filename, subgr_name, current_time, spectrum_line, metadata, meta_desc)
    
    print(i)
