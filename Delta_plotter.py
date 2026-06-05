# -*- coding: utf-8 -*-
"""
Created on Tue Oct 21 17:35:21 2025

@author: nemat002
"""



import numpy as np
import matplotlib.pyplot as plt




Delta_C_data = np.loadtxt("Delta_C_data.csv", delimiter=',')
Delta_W_data = np.loadtxt("Delta_W_data.csv", delimiter=',')

x = Delta_W_data[0,:]

# pure fit data
pure_exponents = np.loadtxt('pure_organoid_exponents.csv', delimiter=',')
beta_w = pure_exponents[0,0]
# pure fit data

y_w     = Delta_W_data[1,:]
y_w_err = Delta_W_data[2,:]

y_c     = Delta_C_data[1,:]
y_c_err = Delta_C_data[2,:]

# W_mix_fit_smples_coefs = np.loadtxt("W_mix_fit_smples_coefs.csv", delimiter=',')

# a = np.mean(W_mix_fit_smples_coefs[0,:])
# b = np.mean(W_mix_fit_smples_coefs[1,:])

# # L = 0.56
# # k = 0.108
# # x0 = 38.8
# C_mix_fit_smples_coefs = np.loadtxt("C_mix_fit_smples_coefs.csv", delimiter=',')
# L  = np.mean(C_mix_fit_smples_coefs[0,:])
# x0 = np.mean(C_mix_fit_smples_coefs[1,:])
# k  = np.mean(C_mix_fit_smples_coefs[2,:])
# y0 = np.mean(C_mix_fit_smples_coefs[3,:])

plt.plot(x, y_w , color='m', label=r'$\Delta_W(t)$')
# plt.plot(x, beta_w -2*a*x-b, linestyle='--')
plt.fill_between(x, y_w-y_w_err, y_w+y_w_err, color='m', alpha=0.2)

plt.plot(x, y_c , color='g', label=r'$\Delta_C(t)$')
# plt.plot(x, L*k* np.exp(-k*(x-x0)) * (1+np.exp(-k*(x-x0)) )**(-2) , linestyle='--')
plt.fill_between(x, y_c-y_c_err, y_c+y_c_err, color='g', alpha=0.2)

plt.xlabel(r'$t$'+' (h)', fontsize=20)
plt.ylabel(r'$\Delta_W(t)$'+' and '+r'$\Delta_C(t)$', fontsize=20)
# plt.ylabel(r'$$', fontsize=15)
plt.legend(fontsize=20)
plt.xticks(fontsize=15)
plt.yticks(fontsize=15)
plt.tight_layout()
plt.savefig("Delta_both.PNG", dpi=300)

