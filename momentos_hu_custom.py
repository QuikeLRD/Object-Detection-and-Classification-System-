
import numpy as np

def momento_inicial(f, p, q):
    yy, xx = np.indices(f.shape)
    return np.sum((xx**p) * (yy**q) * f)

def momento_central(f, p, q, xc, yc):
    yy, xx = np.indices(f.shape)
    return np.sum(((xx - xc)**p) * ((yy - yc)**q) * f)

def momento_normalizado(u_pq, u00, p, q):
    gamma = ((p + q) / 2) + 1
    return u_pq / (u00 ** gamma) if u00 != 0 else 0

def calcular_momentos_hu(mask):

    f2 = mask.astype(np.float64)

    m00 = momento_inicial(f2, 0, 0)
    m01 = momento_inicial(f2, 0, 1)
    m10 = momento_inicial(f2, 1, 0)

    xc = m10 / m00
    yc = m01 / m00

    u00 = momento_central(f2, 0, 0, xc, yc)
    u20 = momento_central(f2, 2, 0, xc, yc)
    u02 = momento_central(f2, 0, 2, xc, yc)
    u11 = momento_central(f2, 1, 1, xc, yc)
    u30 = momento_central(f2, 3, 0, xc, yc)
    u12 = momento_central(f2, 1, 2, xc, yc)
    u21 = momento_central(f2, 2, 1, xc, yc)
    u03 = momento_central(f2, 0, 3, xc, yc)

    n20 = momento_normalizado(u20, u00, 2, 0)
    n02 = momento_normalizado(u02, u00, 0, 2)
    n11 = momento_normalizado(u11, u00, 1, 1)
    n30 = momento_normalizado(u30, u00, 3, 0)
    n12 = momento_normalizado(u12, u00, 1, 2)
    n21 = momento_normalizado(u21, u00, 2, 1)
    n03 = momento_normalizado(u03, u00, 0, 3)

    hu1 = n20 + n02
    hu2 = (n20 - n02)**2 + 4*(n11**2)
    hu3 = (n30 - 3*n12)**2 + (3*n21 - n03)**2
    hu4 = (n30 + n12)**2 + (n21 + n03)**2
    hu5 = ((n30 - 3*n12)*(n30 + n12)*((n30 + n12)**2 - 3*(n21 + n03)**2) +
           (3*n21 - n03)*(n21 + n03)*(3*(n30 + n12)**2 - (n21 + n03)**2))
    hu6 = ((n20 - n02)*((n30 + n12)**2 - (n21 + n03)**2) +
           4*n11*(n30 + n12)*(n21 + n03))
    hu7 = ((3*n21 - n03)*(n30 + n12)*((n30 + n12)**2 - 3*(n21 + n03)**2) -
           (3*n12 - n30)*(n21 + n03)*(3*(n30 + n12)**2 - (n21 + n03)**2))

    momentosHU = np.array([hu1, hu2, hu3, hu4, hu5, hu6, hu7])
    return momentosHU