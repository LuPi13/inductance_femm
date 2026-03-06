import femm
import numpy as np

from parameters import *

def draw_rectangle(x1, y1, x2, y2):
    femm.mi_addnode(x1, y1)
    femm.mi_addnode(x1, y2)
    femm.mi_addnode(x2, y1)
    femm.mi_addnode(x2, y2)
    femm.mi_addsegment(x1, y1, x1, y2)
    femm.mi_addsegment(x1, y2, x2, y2)
    femm.mi_addsegment(x2, y2, x2, y1)
    femm.mi_addsegment(x2, y1, x1, y1)

def draw_circle(x, y, r):
    femm.mi_addnode(x + r, y)
    femm.mi_addnode(x - r, y)
    femm.mi_addarc(x + r, y, x - r, y, 180, 5)
    femm.mi_addarc(x - r, y, x + r, y, 180, 5)

def add_label(x, y, name, angle, group):
    femm.mi_clearselected()
    femm.mi_addblocklabel(x, y)
    femm.mi_selectlabel(x, y)
    femm.mi_setblockprop(name, 1, 0, 'None', angle, group, 0)
    femm.mi_clearselected()


femm.openfemm()
femm.newdocument(0)
femm.mi_saveas('temp.fem')

# 재료 설정
femm.mi_getmaterial('N42') # 자석
femm.mi_getmaterial('Air') # 공기

femm.mi_getmaterial('M-19 Steel')
femm.mi_modifymaterial('M-19 Steel', 0, '35H440') #철심 물성

# 코일 재료 설정
femm.mi_addmaterial('a+', 1, 1, 0, 0, 56)
femm.mi_addmaterial('a-', 1, 1, 0, 0, 56)
femm.mi_addmaterial('b+', 1, 1, 0, 0, 56)
femm.mi_addmaterial('b-', 1, 1, 0, 0, 56)
femm.mi_addmaterial('c+', 1, 1, 0, 0, 56)
femm.mi_addmaterial('c-', 1, 1, 0, 0, 56)


# 도화지 설정
femm.mi_addboundprop('A_0', 0, 0, 0, 0)
femm.mi_probdef(0, 'millimeters', 'planar', 1e-8, depth, 30)
square = 1000 # 도화지 크기

draw_rectangle(-square / 2, -square / 2, square / 2, square / 2)
femm.mi_selectrectangle(-square / 2, -square / 2, square / 2, square / 2, 4)

femm.mi_setsegmentprop('A_0', 0, 1, 0, 100)
add_label(0, square / 2 - 1, 'Air', 0, 11)


# 스테이터 외경 그리기
draw_circle(0, 0, stator_r)
femm.mi_selectarcsegment(0, stator_r)
femm.mi_selectarcsegment(0, -stator_r)
femm.mi_setarcsegmentprop(1, 'A_0', 0, 0)
femm.mi_clearselected()
femm.mi_zoom(-stator_r - 1, -stator_r - 1, stator_r + 1, stator_r + 1) # 도화지 확대

# 스테이터 그리기
stator_teeth_out_r = stator_r - core_th
stator_theta1 = np.arcsin((stator_teeth_w/2) / stator_teeth_out_r)
femm.mi_addnode(stator_teeth_w/2, stator_teeth_out_r * np.cos(stator_theta1))
femm.mi_addnode(-stator_teeth_w/2, stator_teeth_out_r * np.cos(stator_theta1))

stator_teeth_in_r = stator_teeth_out_r - stator_teeth_l
stator_theta2 = np.arcsin((stator_teeth_w/2) / stator_teeth_in_r)
femm.mi_addnode(stator_teeth_w/2, stator_teeth_in_r * np.cos(stator_theta2))
femm.mi_addnode(-stator_teeth_w/2, stator_teeth_in_r * np.cos(stator_theta2))

femm.mi_addsegment(stator_teeth_w/2, stator_teeth_out_r * np.cos(stator_theta1), stator_teeth_w/2, stator_teeth_in_r * np.cos(stator_theta2))
femm.mi_addsegment(-stator_teeth_w/2, stator_teeth_out_r * np.cos(stator_theta1), -stator_teeth_w/2, stator_teeth_in_r * np.cos(stator_theta2))
femm.mi_addarc(stator_teeth_w/2, stator_teeth_in_r * np.cos(stator_theta2), -stator_teeth_w/2, stator_teeth_in_r * np.cos(stator_theta2), 2 * np.degrees(stator_theta2), 5)

femm.mi_addnode(stator_teeth_out_r * np.sin(np.pi / stator_teeth_count), stator_teeth_out_r * np.cos(np.pi / stator_teeth_count))
femm.mi_addnode(stator_teeth_in_r * np.sin(np.pi / stator_teeth_count), stator_teeth_in_r * np.cos(np.pi / stator_teeth_count))
femm.mi_addsegment(stator_teeth_out_r * np.sin(np.pi / stator_teeth_count), stator_teeth_out_r * np.cos(np.pi / stator_teeth_count), stator_teeth_in_r * np.sin(np.pi / stator_teeth_count), stator_teeth_in_r * np.cos(np.pi / stator_teeth_count))
femm.mi_addarc(stator_teeth_out_r * np.sin(np.pi / stator_teeth_count), stator_teeth_out_r * np.cos(np.pi / stator_teeth_count), stator_teeth_out_r * np.sin(stator_theta1), stator_teeth_out_r * np.cos(stator_theta1), 180/stator_teeth_count - np.degrees(stator_theta1), 5)
femm.mi_addarc(stator_teeth_in_r * np.sin(np.pi / stator_teeth_count), stator_teeth_in_r * np.cos(np.pi / stator_teeth_count), stator_teeth_in_r * np.sin(stator_theta2), stator_teeth_in_r * np.cos(stator_theta2), 180/stator_teeth_count - np.degrees(stator_theta2), 5)

femm.mi_selectcircle(0, 0, stator_r - (core_th/2), 4)
femm.mi_copyrotate2(0, 0, 360 / stator_teeth_count, stator_teeth_count - 1, 4)

for i in range(0, stator_teeth_count, 1):
    first_angle = i * (2 * np.pi / stator_teeth_count) + np.pi / stator_teeth_count
    second_angle = (i+1) * (2 * np.pi / stator_teeth_count) - stator_theta1
    third_angle = (i+1) * (2 * np.pi / stator_teeth_count) - stator_theta2
    femm.mi_addarc(stator_teeth_out_r * np.sin(second_angle), stator_teeth_out_r * np.cos(second_angle), stator_teeth_out_r * np.sin(first_angle), stator_teeth_out_r * np.cos(first_angle), np.degrees(second_angle - first_angle), 5)
    femm.mi_addarc(stator_teeth_in_r * np.sin(third_angle), stator_teeth_in_r * np.cos(third_angle), stator_teeth_in_r * np.sin(first_angle), stator_teeth_in_r * np.cos(first_angle), np.degrees(third_angle - first_angle), 5)

# 로터 그리기
rotor_teeth_out_r = stator_r - core_th - stator_teeth_l - airgap # 회전자 바깥 반지름(teeth 포함)
rotor_theta1 = np.arcsin((rotor_teeth_w/2) / rotor_teeth_out_r)
femm.mi_addnode(rotor_teeth_w/2, rotor_teeth_out_r * np.cos(rotor_theta1))
femm.mi_addnode(-rotor_teeth_w/2, rotor_teeth_out_r * np.cos(rotor_theta1))

rotor_teeth_in_r = rotor_teeth_out_r - rotor_teeth_l
rotor_theta2 = np.arcsin((rotor_teeth_w/2) / rotor_teeth_in_r)
femm.mi_addnode(rotor_teeth_w/2, rotor_teeth_in_r * np.cos(rotor_theta2))
femm.mi_addnode(-rotor_teeth_w/2, rotor_teeth_in_r * np.cos(rotor_theta2))

femm.mi_addsegment(rotor_teeth_w/2, rotor_teeth_out_r * np.cos(rotor_theta1), rotor_teeth_w/2, rotor_teeth_in_r * np.cos(rotor_theta2))
femm.mi_addsegment(-rotor_teeth_w/2, rotor_teeth_out_r * np.cos(rotor_theta1), -rotor_teeth_w/2, rotor_teeth_in_r * np.cos(rotor_theta2))
femm.mi_addarc(rotor_teeth_w/2, rotor_teeth_out_r * np.cos(rotor_theta1), -rotor_teeth_w/2, rotor_teeth_out_r * np.cos(rotor_theta1), 2 * np.degrees(rotor_theta1), 5)

femm.mi_selectcircle(0, 0, rotor_teeth_out_r + (airgap/2), 4)
femm.mi_copyrotate2(0, 0, 360 / rotor_teeth_count, rotor_teeth_count - 1, 4)

for i in range(0, rotor_teeth_count, 1):
    first_angle = i * (2 * np.pi / rotor_teeth_count) + rotor_theta1
    second_angle = (i+1) * (2 * np.pi / rotor_teeth_count) - rotor_theta1
    femm.mi_addarc(rotor_teeth_in_r * np.sin(second_angle), rotor_teeth_in_r * np.cos(second_angle), rotor_teeth_in_r * np.sin(first_angle), rotor_teeth_in_r * np.cos(first_angle), (360 / rotor_teeth_count) - (2 * np.degrees(rotor_theta2)), 5)

pause = input('Press Enter to continue...')