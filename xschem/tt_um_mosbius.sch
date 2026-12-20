v {xschem version=3.1.0 file_version=1.2
}
G {}
K {}
V {}
S {}
E {}
C {devices/ipin.sym} 180 -510 0 0 {name=p17 lab=VAPWR}
C {devices/ipin.sym} 180 -490 0 0 {name=p2 lab=VDPWR}
C {devices/ipin.sym} 180 480 0 0 {name=p3 lab=VGND}
C {devices/iopin.sym} 180 -370 2 0 {name=p5 lab=ua[0]}
C {devices/lab_pin.sym} 320 -370 0 0 {name=p_ibias sig_type=std_logic lab=ua[0]}
C {devices/iopin.sym} 180 -410 2 0 {name=p4a lab=ua[1],ua[2],ua[3]}
C {devices/iopin.sym} 180 -430 2 0 {name=p4b lab=ua[4],ua[5]}
C {devices/lab_pin.sym} 320 -410 0 0 {name=p_busA sig_type=std_logic lab=bus_A[6:1]}
C {devices/lab_pin.sym} 320 -430 0 0 {name=p_busB sig_type=std_logic lab=bus_B[6:1]}
C {devices/lab_pin.sym} 180 -450 0 0 {name=p_ua1 sig_type=std_logic lab=ua[1]}
C {devices/lab_pin.sym} 240 -450 0 1 {name=p_bA1 sig_type=std_logic lab=bus_A[1]}
C {devices/lab_pin.sym} 180 -460 0 0 {name=p_ua2 sig_type=std_logic lab=ua[2]}
C {devices/lab_pin.sym} 240 -460 0 1 {name=p_bA3 sig_type=std_logic lab=bus_A[3]}
C {devices/lab_pin.sym} 180 -470 0 0 {name=p_ua3 sig_type=std_logic lab=ua[3]}
C {devices/lab_pin.sym} 240 -470 0 1 {name=p_bA5 sig_type=std_logic lab=bus_A[5]}
C {devices/lab_pin.sym} 180 -480 0 0 {name=p_ua4 sig_type=std_logic lab=ua[4]}
C {devices/lab_pin.sym} 240 -480 0 1 {name=p_bB2 sig_type=std_logic lab=bus_B[2]}
C {devices/lab_pin.sym} 180 -490 0 0 {name=p_ua5 sig_type=std_logic lab=ua[5]}
C {devices/lab_pin.sym} 240 -490 0 1 {name=p_bB4 sig_type=std_logic lab=bus_B[4]}
C {shift_reg.sym} -330 -330 0 0 {name=x1}
C {devices/lab_pin.sym} -480 -420 0 0 {name=p6 sig_type=std_logic lab=VDPWR}
C {devices/lab_pin.sym} -480 -240 0 0 {name=p7 sig_type=std_logic lab=VGND}
C {devices/ipin.sym} -480 -360 0 0 {name=p18 lab=clk}
C {devices/ipin.sym} -480 -340 0 0 {name=p19 lab=ui_in[0]}
C {devices/ipin.sym} -480 -320 0 0 {name=p20 lab=rst_n}
C {devices/ipin.sym} -480 -300 0 0 {name=p1 lab=ui_in[1]}
C {devices/opin.sym} -130 -320 0 0 {name=p21 lab=uo_out[0]}
C {devices/lab_pin.sym} -160 -360 0 1 {name=p8 sig_type=std_logic lab=reg[191:0]}
C {mosbius.sym} 320 500 0 0 {name=x2}
C {sg13cmos5l_stdcells/sg13cmos5l_tielo.sym} -400 100 0 0 {name=xtie_uo[7:1] VDD=VDPWR VSS=VGND prefix=sg13cmos5l_ }
C {devices/opin.sym} -340 100 0 0 {name=ptie_uo lab=uo_out[7:1]}
N -400 100 -340 100 {lab=uo_out[7:1]}
C {sg13cmos5l_stdcells/sg13cmos5l_tielo.sym} -400 140 0 0 {name=xtie_uio[7:0] VDD=VDPWR VSS=VGND prefix=sg13cmos5l_ }
C {devices/opin.sym} -340 140 0 0 {name=ptie_uio lab=uio_out[7:0]}
N -400 140 -340 140 {lab=uio_out[7:0]}
C {sg13cmos5l_stdcells/sg13cmos5l_tielo.sym} -400 180 0 0 {name=xtie_oe[7:0] VDD=VDPWR VSS=VGND prefix=sg13cmos5l_ }
C {devices/opin.sym} -340 180 0 0 {name=ptie_oe lab=uio_oe[7:0]}
N -400 180 -340 180 {lab=uio_oe[7:0]}
C {devices/lab_pin.sym} 250 -270 0 0 {name=pcfg_0 sig_type=std_logic lab=reg[170],reg[169],reg[168],reg[174],reg[173],reg[172]}
C {devices/lab_pin.sym} 750 -270 0 1 {name=pmos_0 sig_type=std_logic lab=cfg_bus_pwr}
C {devices/lab_pin.sym} 250 -250 0 0 {name=pcfg_1 sig_type=std_logic lab=reg[5],reg[3],reg[1],reg[4],reg[2],reg[0]}
C {devices/lab_pin.sym} 750 -250 0 1 {name=pmos_1 sig_type=std_logic lab=cfg_bus_short}
C {devices/lab_pin.sym} 250 -230 0 0 {name=pcfg_2 sig_type=std_logic lab=reg[76],reg[74],reg[72]}
C {devices/lab_pin.sym} 750 -230 0 1 {name=pmos_2 sig_type=std_logic lab=cfga_dpn_inp}
C {devices/lab_pin.sym} 250 -210 0 0 {name=pcfg_3 sig_type=std_logic lab=reg[83],reg[81],reg[79],reg[82],reg[80],reg[78]}
C {devices/lab_pin.sym} 750 -210 0 1 {name=pmos_3 sig_type=std_logic lab=cfga_dpn_outp}
C {devices/lab_pin.sym} 250 -190 0 0 {name=pcfg_4 sig_type=std_logic lab=reg[94],reg[92],reg[90]}
C {devices/lab_pin.sym} 750 -190 0 1 {name=pmos_4 sig_type=std_logic lab=cfga_dpp_inp}
C {devices/lab_pin.sym} 250 -170 0 0 {name=pcfg_5 sig_type=std_logic lab=reg[101],reg[99],reg[97],reg[100],reg[98],reg[96]}
C {devices/lab_pin.sym} 750 -170 0 1 {name=pmos_5 sig_type=std_logic lab=cfga_dpp_outp}
C {devices/lab_pin.sym} 250 -150 0 0 {name=pcfg_6 sig_type=std_logic lab=reg[65],reg[63],reg[61],reg[64],reg[62],reg[60]}
C {devices/lab_pin.sym} 750 -150 0 1 {name=pmos_6 sig_type=std_logic lab=cfga_mirn_a}
C {devices/lab_pin.sym} 250 -130 0 0 {name=pcfg_7 sig_type=std_logic lab=reg[113],reg[111],reg[109],reg[112],reg[110],reg[108]}
C {devices/lab_pin.sym} 750 -130 0 1 {name=pmos_7 sig_type=std_logic lab=cfga_mirp_a}
C {devices/lab_pin.sym} 250 -110 0 0 {name=pcfg_8 sig_type=std_logic lab=reg[35],reg[33],reg[31],reg[34],reg[32],reg[30]}
C {devices/lab_pin.sym} 750 -110 0 1 {name=pmos_8 sig_type=std_logic lab=cfga_nfeta_d}
C {devices/lab_pin.sym} 250 -90 0 0 {name=pcfg_9 sig_type=std_logic lab=reg[59],reg[57],reg[55],reg[58],reg[56],reg[54]}
C {devices/lab_pin.sym} 750 -90 0 1 {name=pmos_9 sig_type=std_logic lab=cfga_nfeta_g}
C {devices/lab_pin.sym} 250 -70 0 0 {name=pcfg_10 sig_type=std_logic lab=reg[29],reg[27],reg[25],reg[28],reg[26],reg[24]}
C {devices/lab_pin.sym} 750 -70 0 1 {name=pmos_10 sig_type=std_logic lab=cfga_nfeta_s}
C {devices/lab_pin.sym} 250 -50 0 0 {name=pcfg_11 sig_type=std_logic lab=reg[22],reg[20],reg[18]}
C {devices/lab_pin.sym} 750 -50 0 1 {name=pmos_11 sig_type=std_logic lab=cfga_otan_inp}
C {devices/lab_pin.sym} 250 -30 0 0 {name=pcfg_12 sig_type=std_logic lab=reg[11],reg[9],reg[7],reg[10],reg[8],reg[6]}
C {devices/lab_pin.sym} 750 -30 0 1 {name=pmos_12 sig_type=std_logic lab=cfga_otan_outp}
C {devices/lab_pin.sym} 250 -10 0 0 {name=pcfg_13 sig_type=std_logic lab=reg[149],reg[147],reg[145],reg[148],reg[146],reg[144]}
C {devices/lab_pin.sym} 750 -10 0 1 {name=pmos_13 sig_type=std_logic lab=cfga_pfeta_d}
C {devices/lab_pin.sym} 250 10 0 0 {name=pcfg_14 sig_type=std_logic lab=reg[125],reg[123],reg[121],reg[124],reg[122],reg[120]}
C {devices/lab_pin.sym} 750 10 0 1 {name=pmos_14 sig_type=std_logic lab=cfga_pfeta_g}
C {devices/lab_pin.sym} 250 30 0 0 {name=pcfg_15 sig_type=std_logic lab=reg[155],reg[153],reg[151],reg[154],reg[152],reg[150]}
C {devices/lab_pin.sym} 750 30 0 1 {name=pmos_15 sig_type=std_logic lab=cfga_pfeta_s}
C {devices/lab_pin.sym} 250 50 0 0 {name=pcfg_16 sig_type=std_logic lab=reg[77],reg[75],reg[73]}
C {devices/lab_pin.sym} 750 50 0 1 {name=pmos_16 sig_type=std_logic lab=cfgb_dpn_inm}
C {devices/lab_pin.sym} 250 70 0 0 {name=pcfg_17 sig_type=std_logic lab=reg[89],reg[87],reg[85],reg[88],reg[86],reg[84]}
C {devices/lab_pin.sym} 750 70 0 1 {name=pmos_17 sig_type=std_logic lab=cfgb_dpn_outm}
C {devices/lab_pin.sym} 250 90 0 0 {name=pcfg_18 sig_type=std_logic lab=reg[95],reg[93],reg[91]}
C {devices/lab_pin.sym} 750 90 0 1 {name=pmos_18 sig_type=std_logic lab=cfgb_dpp_inm}
C {devices/lab_pin.sym} 250 110 0 0 {name=pcfg_19 sig_type=std_logic lab=reg[107],reg[105],reg[103],reg[106],reg[104],reg[102]}
C {devices/lab_pin.sym} 750 110 0 1 {name=pmos_19 sig_type=std_logic lab=cfgb_dpp_outm}
C {devices/lab_pin.sym} 250 130 0 0 {name=pcfg_20 sig_type=std_logic lab=reg[71],reg[69],reg[67],reg[70],reg[68],reg[66]}
C {devices/lab_pin.sym} 750 130 0 1 {name=pmos_20 sig_type=std_logic lab=cfgb_mirn_b}
C {devices/lab_pin.sym} 250 150 0 0 {name=pcfg_21 sig_type=std_logic lab=reg[119],reg[117],reg[115],reg[118],reg[116],reg[114]}
C {devices/lab_pin.sym} 750 150 0 1 {name=pmos_21 sig_type=std_logic lab=cfgb_mirp_b}
C {devices/lab_pin.sym} 250 170 0 0 {name=pcfg_22 sig_type=std_logic lab=reg[47],reg[45],reg[43],reg[46],reg[44],reg[42]}
C {devices/lab_pin.sym} 750 170 0 1 {name=pmos_22 sig_type=std_logic lab=cfgb_nfetb_d}
C {devices/lab_pin.sym} 250 190 0 0 {name=pcfg_23 sig_type=std_logic lab=reg[53],reg[51],reg[49],reg[52],reg[50],reg[48]}
C {devices/lab_pin.sym} 750 190 0 1 {name=pmos_23 sig_type=std_logic lab=cfgb_nfetb_g}
C {devices/lab_pin.sym} 250 210 0 0 {name=pcfg_24 sig_type=std_logic lab=reg[41],reg[39],reg[37],reg[40],reg[38],reg[36]}
C {devices/lab_pin.sym} 750 210 0 1 {name=pmos_24 sig_type=std_logic lab=cfgb_nfetb_s}
C {devices/lab_pin.sym} 250 230 0 0 {name=pcfg_25 sig_type=std_logic lab=reg[23],reg[21],reg[19]}
C {devices/lab_pin.sym} 750 230 0 1 {name=pmos_25 sig_type=std_logic lab=cfgb_otan_inm}
C {devices/lab_pin.sym} 250 250 0 0 {name=pcfg_26 sig_type=std_logic lab=reg[17],reg[15],reg[13],reg[16],reg[14],reg[12]}
C {devices/lab_pin.sym} 750 250 0 1 {name=pmos_26 sig_type=std_logic lab=cfgb_otan_outm}
C {devices/lab_pin.sym} 250 270 0 0 {name=pcfg_27 sig_type=std_logic lab=reg[137],reg[135],reg[133],reg[136],reg[134],reg[132]}
C {devices/lab_pin.sym} 750 270 0 1 {name=pmos_27 sig_type=std_logic lab=cfgb_pfetb_d}
C {devices/lab_pin.sym} 250 290 0 0 {name=pcfg_28 sig_type=std_logic lab=reg[131],reg[129],reg[127],reg[130],reg[128],reg[126]}
C {devices/lab_pin.sym} 750 290 0 1 {name=pmos_28 sig_type=std_logic lab=cfgb_pfetb_g}
C {devices/lab_pin.sym} 250 310 0 0 {name=pcfg_29 sig_type=std_logic lab=reg[143],reg[141],reg[139],reg[142],reg[140],reg[138]}
C {devices/lab_pin.sym} 750 310 0 1 {name=pmos_29 sig_type=std_logic lab=cfgb_pfetb_s}
C {devices/lab_pin.sym} 250 330 0 0 {name=pcfg_30 sig_type=std_logic lab=reg[175]}
C {devices/lab_pin.sym} 750 330 0 1 {name=pmos_30 sig_type=std_logic lab=ctrl_dpn_source}
C {devices/lab_pin.sym} 250 350 0 0 {name=pcfg_31 sig_type=std_logic lab=reg[181],reg[180]}
C {devices/lab_pin.sym} 750 350 0 1 {name=pmos_31 sig_type=std_logic lab=ctrl_dpn_tail}
C {devices/lab_pin.sym} 250 370 0 0 {name=pcfg_32 sig_type=std_logic lab=reg[171]}
C {devices/lab_pin.sym} 750 370 0 1 {name=pmos_32 sig_type=std_logic lab=ctrl_dpp_source}
C {devices/lab_pin.sym} 250 390 0 0 {name=pcfg_33 sig_type=std_logic lab=reg[163],reg[162]}
C {devices/lab_pin.sym} 750 390 0 1 {name=pmos_33 sig_type=std_logic lab=ctrl_dpp_tail}
C {devices/lab_pin.sym} 250 410 0 0 {name=pcfg_34 sig_type=std_logic lab=reg[179],reg[178]}
C {devices/lab_pin.sym} 750 410 0 1 {name=pmos_34 sig_type=std_logic lab=ctrl_mirn_a}
C {devices/lab_pin.sym} 250 430 0 0 {name=pcfg_35 sig_type=std_logic lab=reg[177],reg[176]}
C {devices/lab_pin.sym} 750 430 0 1 {name=pmos_35 sig_type=std_logic lab=ctrl_mirn_b}
C {devices/lab_pin.sym} 250 450 0 0 {name=pcfg_36 sig_type=std_logic lab=reg[167],reg[166]}
C {devices/lab_pin.sym} 750 450 0 1 {name=pmos_36 sig_type=std_logic lab=ctrl_mirp_a}
C {devices/lab_pin.sym} 250 470 0 0 {name=pcfg_37 sig_type=std_logic lab=reg[165],reg[164]}
C {devices/lab_pin.sym} 750 470 0 1 {name=pmos_37 sig_type=std_logic lab=ctrl_mirp_b}
C {devices/lab_pin.sym} 250 490 0 0 {name=pcfg_38 sig_type=std_logic lab=reg[187]}
C {devices/lab_pin.sym} 750 490 0 1 {name=pmos_38 sig_type=std_logic lab=ctrl_nfeta_source}
C {devices/lab_pin.sym} 250 510 0 0 {name=pcfg_39 sig_type=std_logic lab=reg[188],reg[189]}
C {devices/lab_pin.sym} 750 510 0 1 {name=pmos_39 sig_type=std_logic lab=ctrl_nfeta_width}
C {devices/lab_pin.sym} 250 530 0 0 {name=pcfg_40 sig_type=std_logic lab=reg[186]}
C {devices/lab_pin.sym} 750 530 0 1 {name=pmos_40 sig_type=std_logic lab=ctrl_nfetb_source}
C {devices/lab_pin.sym} 250 550 0 0 {name=pcfg_41 sig_type=std_logic lab=reg[184],reg[185]}
C {devices/lab_pin.sym} 750 550 0 1 {name=pmos_41 sig_type=std_logic lab=ctrl_nfetb_width}
C {devices/lab_pin.sym} 250 570 0 0 {name=pcfg_42 sig_type=std_logic lab=reg[191],reg[190]}
C {devices/lab_pin.sym} 750 570 0 1 {name=pmos_42 sig_type=std_logic lab=ctrl_otan_mode}
C {devices/lab_pin.sym} 250 590 0 0 {name=pcfg_43 sig_type=std_logic lab=reg[183],reg[182]}
C {devices/lab_pin.sym} 750 590 0 1 {name=pmos_43 sig_type=std_logic lab=ctrl_otan_tail}
C {devices/lab_pin.sym} 250 610 0 0 {name=pcfg_44 sig_type=std_logic lab=reg[158]}
C {devices/lab_pin.sym} 750 610 0 1 {name=pmos_44 sig_type=std_logic lab=ctrl_pfeta_source}
C {devices/lab_pin.sym} 250 630 0 0 {name=pcfg_45 sig_type=std_logic lab=reg[156],reg[157]}
C {devices/lab_pin.sym} 750 630 0 1 {name=pmos_45 sig_type=std_logic lab=ctrl_pfeta_width}
C {devices/lab_pin.sym} 250 650 0 0 {name=pcfg_46 sig_type=std_logic lab=reg[159]}
C {devices/lab_pin.sym} 750 650 0 1 {name=pmos_46 sig_type=std_logic lab=ctrl_pfetb_source}
C {devices/lab_pin.sym} 250 670 0 0 {name=pcfg_47 sig_type=std_logic lab=reg[160],reg[161]}
C {devices/lab_pin.sym} 750 670 0 1 {name=pmos_47 sig_type=std_logic lab=ctrl_pfetb_width}
