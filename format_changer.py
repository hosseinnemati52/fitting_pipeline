#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri May 22 12:12:44 2026

@author: hossein
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from collections import defaultdict
import os
from scipy.stats import pearsonr
import subprocess
import sys

def indices_in_subset(list_1, list_2):
    subset = set(list_2)
    indices = []
    subset_sorted = []
    for i in range(len(list_1)):
        if list_1[i] in subset:
            indices.append(i)
            subset_sorted.append(list_1[i])
            
    return indices, subset_sorted

def filter_by_indices(indices, arr):
    out = np.zeros((len(indices), arr.shape[1]), dtype=arr.dtype)

    for i in range(len(indices)):
        out[i] = arr[indices[i]]

    return out



# read_folder_name  = 'Sebas_new_data_orig'
read_folder_name = 'Sebas_new_data_filtered'

w_mat_pure = np.loadtxt(read_folder_name+"/pure_w/w_mat.txt", delimiter=',')
c_mat_pure = np.loadtxt(read_folder_name+"/pure_c/c_mat.txt", delimiter=',')

n_times = np.shape(w_mat_pure)[1]
time= 5 *np.linspace(0,n_times-1,n_times)


w_mat_mix = np.loadtxt(read_folder_name+"/mix/w_mat.txt", delimiter=',')
c_mat_mix = np.loadtxt(read_folder_name+"/mix/c_mat.txt", delimiter=',')

n_orgs_mix = np.shape(w_mat_mix)[0]
n_orgs_w = np.shape(w_mat_pure)[0]
n_orgs_c = np.shape(c_mat_pure)[0]

outliers = []
# for org_c in range(n_orgs_c):
#     # if c_mat_pure[org_c, -2]>1000 and c_mat_pure[org_c, -1]<c_mat_pure[org_c, -2]:
#     if np.any(np.diff(c_mat_pure[org_c])<-200):
#         outliers.append(org_c)
        
c_mat_pure = np.delete(c_mat_pure, outliers, axis=0)
n_orgs_c = np.shape(c_mat_pure)[0]
# avg = np.mean(c_mat_pure, axis=0)
# err = np.std(c_mat_pure, axis=0)/np.sqrt(n_orgs-1)

# c_mat_pure_norm = c_mat_pure/c_mat_pure[:,[0]]
# avg_norm = np.mean(c_mat_pure_norm, axis=0)
# err_norm = np.std(c_mat_pure_norm, axis=0)/np.sqrt(n_orgs-1)

# plt.figure()
# for org_c in range(n_orgs):
#     plt.plot(time, c_mat_pure[org_c], color='g')
# plt.plot(time, c_mat_pure[org_c], color='g')

# plt.yscale("log")
# plt.show()


C_pure = np.zeros((len(time), n_orgs_c+1))
W_pure = np.zeros((len(time), n_orgs_w+1))

C_mix = np.zeros((len(time), n_orgs_mix+1))
W_mix = np.zeros((len(time), n_orgs_mix+1))


C_pure[:,0] = time
W_pure[:,0] = time
C_mix[:,0] = time
W_mix[:,0] = time

for i in range(n_orgs_w):
    W_pure[:,i+1] = w_mat_pure[i,:]

for i in range(n_orgs_c):
    C_pure[:,i+1] = c_mat_pure[i,:]

for i in range(n_orgs_mix):
    C_mix[:,i+1] = c_mat_mix[i,:]
    W_mix[:,i+1] = w_mat_mix[i,:]

np.savetxt('WT_pure.csv', X=W_pure, delimiter=',', fmt='%.0f')
np.savetxt('C_pure.csv', X=C_pure, delimiter=',', fmt='%.0f')
np.savetxt('WT_mix.csv', X=W_mix, delimiter=',', fmt='%.0f')
np.savetxt('C_mix.csv', X=C_mix, delimiter=',', fmt='%.0f')


