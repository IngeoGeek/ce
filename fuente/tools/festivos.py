# -*- coding: utf-8 -*-
"""Festivos de Colombia (Ley 51 de 1983) y cómputo de días hábiles.
Uso: python3 festivos.py 2027            -> lista festivos
     python3 festivos.py habiles 2027-05-06 10   -> último día de un término de 10 días hábiles que corre desde el día siguiente
"""
import sys, datetime as dt
def pascua(y):
    a=y%19;b=y//100;c=y%100;d=b//4;e=b%4;f=(b+8)//25;g=(b-f+1)//3;h=(19*a+b-d-g+15)%30;i=c//4;k=c%4
    l=(32+2*e+2*i-h-k)%7;m=(a+11*h+22*l)//451;mes=(h+l-7*m+114)//31;dia=((h+l-7*m+114)%31)+1
    return dt.date(y,mes,dia)
def lunes(d): return d + dt.timedelta(days=(7-d.weekday())%7)
def festivos(y):
    D=dt.date; p=pascua(y); td=dt.timedelta
    fij=[D(y,1,1),D(y,5,1),D(y,7,20),D(y,8,7),D(y,12,8),D(y,12,25),p-td(3),p-td(2)]
    emi=[D(y,1,6),D(y,3,19),D(y,6,29),D(y,8,15),D(y,10,12),D(y,11,1),D(y,11,11),p+td(43),p+td(64),p+td(71)]
    return sorted(set(fij+[lunes(x) for x in emi]))
def habil(d): return d.weekday()<5 and d not in festivos(d.year)
def suma_habiles(desde, n):
    d=desde; c=0
    while c<n:
        d+=dt.timedelta(days=1)
        if habil(d): c+=1
    return d
DIAS=['lunes','martes','miércoles','jueves','viernes','sábado','domingo']
if __name__=='__main__':
    if sys.argv[1]=='habiles':
        d=dt.date.fromisoformat(sys.argv[2]); r=suma_habiles(d,int(sys.argv[3])); print(r, DIAS[r.weekday()])
    else:
        for f in festivos(int(sys.argv[1])): print(f, DIAS[f.weekday()])
