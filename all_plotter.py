# -*- coding: utf-8 -*-
"""
Created on Mon Mar  9 10:20:37 2026

@author: Nemat002
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os

# exp data
overal_WT_pure = np.loadtxt('overal_WT_pure.csv',  delimiter=',')
overal_C_pure = np.loadtxt('overal_C_pure.csv',  delimiter=',')
overal_WT_mix = np.loadtxt('overal_WT_mix.csv',  delimiter=',')
overal_C_mix = np.loadtxt('overal_C_mix.csv',  delimiter=',')
time_exp = overal_WT_pure[0,:]
# exp data

t_max = 75

# pure fit data
pure_exponents = np.loadtxt('pure_organoid_exponents.csv', delimiter=',')
beta_0_w = pure_exponents[0,0]
beta_0_c = pure_exponents[0,1]
time_pure = np.linspace(0, t_max, 1000)
w_norm_pure_fit = np.exp(beta_0_w*time_pure)
c_norm_pure_fit = np.exp(beta_0_c*time_pure)
# pure fit data

n_dt_fit_mix = 1000
time_mix = np.linspace(0, t_max, n_dt_fit_mix)
# mix W fit data
W_mix_fit_smples_coefs = np.loadtxt("W_mix_fit_smples_coefs.csv", delimiter=',')
a_list = W_mix_fit_smples_coefs[0,:]
b_list = W_mix_fit_smples_coefs[1,:]
c_list = W_mix_fit_smples_coefs[2,:]
n_samples_w = len(a_list)
w_mix_all_fits = np.zeros((n_samples_w, n_dt_fit_mix))
for i in range(n_samples_w):
    w_mix_all_fits[i,:] = np.exp(a_list[i]*time_mix**2 + b_list[i]*time_mix + c_list[i])
w_mix_norm_avg = np.mean(w_mix_all_fits, axis=0)
w_mix_norm_std = np.std(w_mix_all_fits, axis=0)
w_mix_norm_upper = w_mix_norm_avg + w_mix_norm_std
w_mix_norm_lower = w_mix_norm_avg - w_mix_norm_std 
# mix W fit data


# mix C fit data
C_mix_fit_smples_coefs = np.loadtxt("C_mix_fit_smples_coefs.csv", delimiter=',')
list_L  = C_mix_fit_smples_coefs[0,:]
list_x0 = C_mix_fit_smples_coefs[1,:]
list_k  = C_mix_fit_smples_coefs[2,:]
list_y0 = C_mix_fit_smples_coefs[3,:]
n_samples_c = len(list_L)
c_mix_all_fits = np.zeros((n_samples_c, n_dt_fit_mix))
for i in range(n_samples_c):
    c_mix_all_fits[i,:] = np.exp(beta_0_c*time_mix + list_y0[i] + list_L[i] / (1 + np.exp(-list_k[i]*(time_mix-list_x0[i]))) )  
c_mix_norm_avg = np.mean(c_mix_all_fits, axis=0)
c_mix_norm_std = np.std(c_mix_all_fits, axis=0)
c_mix_norm_upper = c_mix_norm_avg + c_mix_norm_std
c_mix_norm_lower = c_mix_norm_avg - c_mix_norm_std 
# mix C fit data



# plotting
plt.figure()
plt.errorbar(time_exp, overal_WT_pure[1,:], xerr=None, yerr=overal_WT_pure[2,:], fmt='o', color='m', ecolor='m', capsize=2, label='pure WT')
plt.errorbar(time_exp, overal_C_pure[1,:], xerr=None, yerr=overal_C_pure[2,:], fmt='o', color='g', ecolor='g', capsize=2, label='pure C')
plt.errorbar(time_exp, overal_WT_mix[1,:], xerr=None, yerr=overal_WT_mix[2,:], fmt='s', color='m', ecolor='m', capsize=2, label='mixed WT', mfc='none')
plt.errorbar(time_exp, overal_C_mix[1,:], xerr=None, yerr=overal_C_mix[2,:], fmt='s', color='g', ecolor='g', capsize=2, label='mixed C', mfc='none')

plt.plot(time_pure, w_norm_pure_fit , color='m', linestyle='--')
plt.plot(time_pure, c_norm_pure_fit , color='g', linestyle='--')

plt.plot(time_mix, w_mix_norm_avg , color='m')
plt.fill_between(time_mix, w_mix_norm_lower, w_mix_norm_upper, color='m', alpha=0.2, zorder=10000)

plt.plot(time_mix, c_mix_norm_avg , color='g')
plt.fill_between(time_mix, c_mix_norm_lower, c_mix_norm_upper, color='g', alpha=0.2, zorder=10000)

plt.yscale('log')
plt.xlabel(r'$t$'+' (h)', fontsize=20)
plt.ylabel(r'$\langle{{N(t)\;/\;N(0)}\rangle}$', fontsize=20)
plt.tick_params(axis="x", which="major", labelsize=15)  # big font for 10^n
plt.tick_params(axis="x", which="minor", labelsize=15)   # small font for in-between
plt.tick_params(axis="y", which="major", labelsize=15)  # big font for 10^n
plt.tick_params(axis="y", which="minor", labelsize=15)   # small font for in-between
plt.legend(fontsize=15)
plt.tight_layout()

plt.savefig("all_fits.PNG", dpi=300)

# plotting

