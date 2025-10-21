# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import sys
print(sys.executable)

### First had to go into Mac Terminal to 
### download trimesh package onto hard drive
import trimesh
import numpy as np

### loads .stl file of baseball's dimensions
mesh = trimesh.load_mesh('baseball.STL')

### defines the axis to rotate on
center = mesh.centroid

### defines each half degree to calculate cross-sectional area for
### and creates data frame to be filled by loop calculations
angles = np.linspace(0, 360, 720)
areas =[]

### loop running the cross-sectional area equation over each half angle
for angle in angles:
    rotation = trimesh.transformations.rotation_matrix(
        np.radians(angle), [0, 1, 0], center
                   )
    rotated = mesh.copy()
    rotated.apply_transform(rotation)
    
    section = rotated.section(plane_origin=center, plane_normal=[0, 0, 1])
    if section is not None:
        slice_2D, _ = section.to_planar()
        areas.append(slice_2D.area)
    
### creating a plot to show changes of cross-setional area as 
### the seams move
import matplotlib.pyplot as plt
plt.plot(angles, areas)
plt.title('Cross-Sectional Area of Each 0.5°')
plt.xlabel('Roation Angles (Degrees)')
plt.ylabel('Cross-sectional Area (mm^2)')
plt.show()
             
print(max(areas))
print(min(areas))

import pandas as pd

df = pd.DataFrame({'angles':angles, 'areas':areas})
print(df)
df.to_csv('/Users/bostynburris/Desktop/baseball_cross_sections.csv', index=False)
