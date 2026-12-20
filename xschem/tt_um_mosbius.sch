v {xschem version=3.1.0 file_version=1.2
}
G {}
K {}
V {}
S {}
E {}
C {shift_reg.sym} -330 -330 0 0 {name=x1}
C {devices/lab_pin.sym} -410 -420 0 0 {name=p6 sig_type=std_logic lab=VDPWR}
C {devices/ipin.sym} -410 -360 0 0 {name=p18 lab=clk}
C {devices/ipin.sym} -410 -340 0 0 {name=p19 lab=ui_in[0]}
C {devices/ipin.sym} -410 -320 0 0 {name=p20 lab=rst_n}
C {devices/ipin.sym} -410 -300 0 0 {name=p1 lab=ui_in[1]}
C {devices/lab_pin.sym} -410 -240 0 0 {name=p7 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} -250 -360 0 1 {name=p8 sig_type=std_logic lab=reg[191:0]}
C {devices/opin.sym} -250 -320 0 0 {name=p21 lab=uo_out[0]}
C {devices/ipin.sym} -600 -520 0 0 {name=p17 lab=VAPWR}
C {devices/ipin.sym} -600 -500 0 0 {name=p2 lab=VDPWR}
C {devices/ipin.sym} -600 -480 0 0 {name=p3 lab=VGND}
C {devices/iopin.sym} -600 -440 0 0 {name=p_ua0 lab=ua[0]}
C {devices/iopin.sym} -600 -420 0 0 {name=p_ua1 lab=ua[1]}
C {devices/iopin.sym} -600 -400 0 0 {name=p_ua2 lab=ua[2]}
C {devices/iopin.sym} -600 -380 0 0 {name=p_ua3 lab=ua[3]}
C {devices/iopin.sym} -600 -360 0 0 {name=p_ua4 lab=ua[4]}
C {devices/iopin.sym} -600 -340 0 0 {name=p_ua5 lab=ua[5]}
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
C {sg13cmos5l_stdcells/sg13cmos5l_antennanp.sym} -340 220 0 0 {name=xant0 VDD=VDPWR VSS=VGND prefix=sg13cmos5l_ }
C {devices/lab_pin.sym} -430 220 0 0 {name=pant0 sig_type=std_logic lab=ui_in[0]}
C {devices/lab_pin.sym} 320 -510 0 0 {name=p_VAPWR sig_type=std_logic lab=VAPWR}
C {devices/lab_pin.sym} 320 -490 0 0 {name=p_VDPWR sig_type=std_logic lab=VDPWR}
C {devices/lab_pin.sym} 320 480 0 0 {name=p_VGND sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 320 -410 0 0 {name=p_bus_A_6_1 sig_type=std_logic lab=bus_A[6],ua[3],bus_A[4],ua[2],bus_A[2],ua[1]}
C {devices/lab_pin.sym} 320 -250 0 0 {name=p_bus_B_6_1 sig_type=std_logic lab=bus_B[6],bus_B[5],ua[5],bus_B[3],ua[4],bus_B[1]}
C {devices/lab_pin.sym} 320 -270 0 0 {name=p_cfg_bus_pwr_6_1 sig_type=std_logic lab=reg[170],reg[169],reg[168],reg[174],reg[173],reg[172]}
C {devices/lab_pin.sym} 320 440 0 0 {name=p_cfg_bus_short_6_1 sig_type=std_logic lab=reg[5],reg[3],reg[1],reg[4],reg[2],reg[0]}
C {devices/lab_pin.sym} 320 -150 0 0 {name=p_cfga_dpn_inp_3_1 sig_type=std_logic lab=reg[76],reg[74],reg[72]}
C {devices/lab_pin.sym} 320 -130 0 0 {name=p_cfga_dpn_outp_6_1 sig_type=std_logic lab=reg[83],reg[81],reg[79],reg[82],reg[80],reg[78]}
C {devices/lab_pin.sym} 320 -110 0 0 {name=p_cfga_dpp_inp_3_1 sig_type=std_logic lab=reg[94],reg[92],reg[90]}
C {devices/lab_pin.sym} 320 -90 0 0 {name=p_cfga_dpp_outp_6_1 sig_type=std_logic lab=reg[101],reg[99],reg[97],reg[100],reg[98],reg[96]}
C {devices/lab_pin.sym} 320 -190 0 0 {name=p_cfga_mirn_a_6_1 sig_type=std_logic lab=reg[65],reg[63],reg[61],reg[64],reg[62],reg[60]}
C {devices/lab_pin.sym} 320 -170 0 0 {name=p_cfga_mirp_a_6_1 sig_type=std_logic lab=reg[113],reg[111],reg[109],reg[112],reg[110],reg[108]}
C {devices/lab_pin.sym} 320 -70 0 0 {name=p_cfga_nfeta_d_6_1 sig_type=std_logic lab=reg[35],reg[33],reg[31],reg[34],reg[32],reg[30]}
C {devices/lab_pin.sym} 320 -50 0 0 {name=p_cfga_nfeta_g_6_1 sig_type=std_logic lab=reg[59],reg[57],reg[55],reg[58],reg[56],reg[54]}
C {devices/lab_pin.sym} 320 -30 0 0 {name=p_cfga_nfeta_s_6_1 sig_type=std_logic lab=reg[29],reg[27],reg[25],reg[28],reg[26],reg[24]}
C {devices/lab_pin.sym} 320 -230 0 0 {name=p_cfga_otan_inp_3_1 sig_type=std_logic lab=reg[22],reg[20],reg[18]}
C {devices/lab_pin.sym} 320 -210 0 0 {name=p_cfga_otan_outp_6_1 sig_type=std_logic lab=reg[11],reg[9],reg[7],reg[10],reg[8],reg[6]}
C {devices/lab_pin.sym} 320 -10 0 0 {name=p_cfga_pfeta_d_6_1 sig_type=std_logic lab=reg[149],reg[147],reg[145],reg[148],reg[146],reg[144]}
C {devices/lab_pin.sym} 320 10 0 0 {name=p_cfga_pfeta_g_6_1 sig_type=std_logic lab=reg[125],reg[123],reg[121],reg[124],reg[122],reg[120]}
C {devices/lab_pin.sym} 320 30 0 0 {name=p_cfga_pfeta_s_6_1 sig_type=std_logic lab=reg[155],reg[153],reg[151],reg[154],reg[152],reg[150]}
C {devices/lab_pin.sym} 320 190 0 0 {name=p_cfgb_dpn_inm_3_1 sig_type=std_logic lab=reg[77],reg[75],reg[73]}
C {devices/lab_pin.sym} 320 210 0 0 {name=p_cfgb_dpn_outm_6_1 sig_type=std_logic lab=reg[89],reg[87],reg[85],reg[88],reg[86],reg[84]}
C {devices/lab_pin.sym} 320 270 0 0 {name=p_cfgb_dpp_inm_3_1 sig_type=std_logic lab=reg[95],reg[93],reg[91]}
C {devices/lab_pin.sym} 320 230 0 0 {name=p_cfgb_dpp_outm_6_1 sig_type=std_logic lab=reg[107],reg[105],reg[103],reg[106],reg[104],reg[102]}
C {devices/lab_pin.sym} 320 150 0 0 {name=p_cfgb_mirn_b_6_1 sig_type=std_logic lab=reg[71],reg[69],reg[67],reg[70],reg[68],reg[66]}
C {devices/lab_pin.sym} 320 170 0 0 {name=p_cfgb_mirp_b_6_1 sig_type=std_logic lab=reg[119],reg[117],reg[115],reg[118],reg[116],reg[114]}
C {devices/lab_pin.sym} 320 250 0 0 {name=p_cfgb_nfetb_d_6_1 sig_type=std_logic lab=reg[47],reg[45],reg[43],reg[46],reg[44],reg[42]}
C {devices/lab_pin.sym} 320 290 0 0 {name=p_cfgb_nfetb_g_6_1 sig_type=std_logic lab=reg[53],reg[51],reg[49],reg[52],reg[50],reg[48]}
C {devices/lab_pin.sym} 320 310 0 0 {name=p_cfgb_nfetb_s_6_1 sig_type=std_logic lab=reg[41],reg[39],reg[37],reg[40],reg[38],reg[36]}
C {devices/lab_pin.sym} 320 130 0 0 {name=p_cfgb_otan_inm_3_1 sig_type=std_logic lab=reg[23],reg[21],reg[19]}
C {devices/lab_pin.sym} 680 440 0 1 {name=p_cfgb_otan_outm_6_1 sig_type=std_logic lab=reg[17],reg[15],reg[13],reg[16],reg[14],reg[12]}
C {devices/lab_pin.sym} 320 330 0 0 {name=p_cfgb_pfetb_d_6_1 sig_type=std_logic lab=reg[137],reg[135],reg[133],reg[136],reg[134],reg[132]}
C {devices/lab_pin.sym} 320 350 0 0 {name=p_cfgb_pfetb_g_6_1 sig_type=std_logic lab=reg[131],reg[129],reg[127],reg[130],reg[128],reg[126]}
C {devices/lab_pin.sym} 320 370 0 0 {name=p_cfgb_pfetb_s_6_1 sig_type=std_logic lab=reg[143],reg[141],reg[139],reg[142],reg[140],reg[138]}
C {devices/lab_pin.sym} 680 -90 0 1 {name=p_ctrl_dpn_source sig_type=std_logic lab=reg[175]}
C {devices/lab_pin.sym} 680 -130 0 1 {name=p_ctrl_dpn_tail_1_0 sig_type=std_logic lab=reg[181],reg[180]}
C {devices/lab_pin.sym} 680 -110 0 1 {name=p_ctrl_dpp_source sig_type=std_logic lab=reg[171]}
C {devices/lab_pin.sym} 680 -150 0 1 {name=p_ctrl_dpp_tail_1_0 sig_type=std_logic lab=reg[163],reg[162]}
C {devices/lab_pin.sym} 680 -210 0 1 {name=p_ctrl_mirn_a_1_0 sig_type=std_logic lab=reg[179],reg[178]}
C {devices/lab_pin.sym} 680 -170 0 1 {name=p_ctrl_mirn_b_1_0 sig_type=std_logic lab=reg[177],reg[176]}
C {devices/lab_pin.sym} 680 -230 0 1 {name=p_ctrl_mirp_a_1_0 sig_type=std_logic lab=reg[167],reg[166]}
C {devices/lab_pin.sym} 680 -190 0 1 {name=p_ctrl_mirp_b_1_0 sig_type=std_logic lab=reg[165],reg[164]}
C {devices/lab_pin.sym} 680 -50 0 1 {name=p_ctrl_nfeta_source sig_type=std_logic lab=reg[187]}
C {devices/lab_pin.sym} 680 -10 0 1 {name=p_ctrl_nfeta_width_1_0 sig_type=std_logic lab=reg[188],reg[189]}
C {devices/lab_pin.sym} 680 30 0 1 {name=p_ctrl_nfetb_source sig_type=std_logic lab=reg[186]}
C {devices/lab_pin.sym} 680 70 0 1 {name=p_ctrl_nfetb_width_1_0 sig_type=std_logic lab=reg[184],reg[185]}
C {devices/lab_pin.sym} 680 -250 0 1 {name=p_ctrl_otan_mode_1_0 sig_type=std_logic lab=reg[191],reg[190]}
C {devices/lab_pin.sym} 680 -270 0 1 {name=p_ctrl_otan_tail_1_0 sig_type=std_logic lab=reg[183],reg[182]}
C {devices/lab_pin.sym} 680 -70 0 1 {name=p_ctrl_pfeta_source sig_type=std_logic lab=reg[158]}
C {devices/lab_pin.sym} 680 -30 0 1 {name=p_ctrl_pfeta_width_1_0 sig_type=std_logic lab=reg[156],reg[157]}
C {devices/lab_pin.sym} 680 10 0 1 {name=p_ctrl_pfetb_source sig_type=std_logic lab=reg[159]}
C {devices/lab_pin.sym} 680 50 0 1 {name=p_ctrl_pfetb_width_1_0 sig_type=std_logic lab=reg[160],reg[161]}
C {devices/lab_pin.sym} 320 -370 0 0 {name=p_ibias sig_type=std_logic lab=ua[0]}
