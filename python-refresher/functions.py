#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Apr 20 16:16:26 2026

@author: tectonics
"""
#1.2
def fahrenheit_to_celcius(temp_f):
    temp_c = ((temp_f - 32) / 1.8)
    return temp_c

fahrenheit_to_celcius(32)
fahrenheit_to_celcius(212)

def stats(data):
    return min(data), max(data)


low = min([4.2, 7.1, 2.9, 8.5, 5.0])
print(low)
high = max([4.2, 7.1, 2.9, 8.5, 5.0])
print(high)


def is_leap_year(year):
    if year/4 == int():
        return year
    elif year/4 ==100:
        return year
    else:
        raise ValueError("not leap year")
        
print(is_leap_year(1900))

print("hallo")