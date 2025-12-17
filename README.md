# i- and n-mACES running software

Calibration, Error diagnosis, Test running, and Measurement.

For historical reasons, current setups (December 2025) for i- and n- mACES are called, maces2 and maces3 in code. maces1 is maces2 but with different optics (mirrors, optical filter, cavtiy length).

1. cofig.py: stores all the necessary paraemters, optimzed for all setups.
2. funtions.py: stores functions to execute data saving and reading, R calibration, and SVD.
3. RunDevices.py: stores functions to run QEpro and other electronics and retrieve data from them.
4. runmaces.py: used for measurement, including R calibration.
5. runmaces_anim.py: used, *only when the RPi is connected to a GUI*, for measurement with animation plots of (1) transmitted spectrum, (2) obtained extinction spectrum, and (3) retrived time series of a species' mixing ratio.
6. calR.py: after having obtained BG, He, and N2 spectra in a designated file, calculate and save R in the same file.
