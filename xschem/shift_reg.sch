v {xschem version=3.1.0 file_version=1.2
}
G {}
K {}
V {}
S {}
E {}
N 110 120 160 120 {lab=reg[191:0]}
C {devices/iopin.sym} 110 -120 0 0 {name=p1 lab=VPWR}
C {devices/iopin.sym} 110 -80 0 0 {name=p2 lab=VGND}
C {devices/ipin.sym} 110 -40 0 0 {name=p3 lab=clk}
C {devices/ipin.sym} 110 0 0 0 {name=p5 lab=dat}
C {devices/ipin.sym} 110 40 0 0 {name=p6 lab=ena}
C {devices/ipin.sym} 110 80 0 0 {name=p7 lab=rstb}
C {devices/opin.sym} 160 120 0 0 {name=p4 lab=reg[191:0]}
C {devices/opin.sym} 160 160 0 0 {name=p8 lab=out}
C {sg13cmos5l_stdcells/sg13cmos5l_inv_16.sym} 60 390 0 0 {name=x16 VDD=VPWR VSS=VGND prefix=sg13cmos5l_ }
C {devices/lab_pin.sym} 20 390 0 0 {name=p_clk sig_type=std_logic lab=clk}
C {devices/lab_pin.sym} 100 390 0 1 {name=p_clkb sig_type=std_logic lab=clkb}
C {shift_reg_len6.sym} 690 -260 0 0 {name=x1}
C {devices/lab_pin.sym} 610 -330 0 0 {name=p_vdd_0 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 610 -280 0 0 {name=p_clkb_0 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 610 -260 0 0 {name=p_din_0 sig_type=std_logic lab=dat}
C {devices/lab_pin.sym} 610 -240 0 0 {name=p_rst_0 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 610 -220 0 0 {name=p_ena_0 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 610 -160 0 0 {name=p_vss_0 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 770 -260 0 1 {name=p_dout_0 sig_type=std_logic lab=chain_0}
C {devices/lab_pin.sym} 770 -220 0 1 {name=p_reg_0 sig_type=std_logic lab=reg[5:0]}
C {shift_reg_len6.sym} 1060 -260 0 0 {name=x2}
C {devices/lab_pin.sym} 980 -330 0 0 {name=p_vdd_1 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 980 -280 0 0 {name=p_clkb_1 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 980 -260 0 0 {name=p_din_1 sig_type=std_logic lab=chain_0}
C {devices/lab_pin.sym} 980 -240 0 0 {name=p_rst_1 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 980 -220 0 0 {name=p_ena_1 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 980 -160 0 0 {name=p_vss_1 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1140 -260 0 1 {name=p_dout_1 sig_type=std_logic lab=chain_1}
C {devices/lab_pin.sym} 1140 -220 0 1 {name=p_reg_1 sig_type=std_logic lab=reg[11:6]}
C {shift_reg_len6.sym} 1430 -260 0 0 {name=x3}
C {devices/lab_pin.sym} 1350 -330 0 0 {name=p_vdd_2 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 1350 -280 0 0 {name=p_clkb_2 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 1350 -260 0 0 {name=p_din_2 sig_type=std_logic lab=chain_1}
C {devices/lab_pin.sym} 1350 -240 0 0 {name=p_rst_2 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 1350 -220 0 0 {name=p_ena_2 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 1350 -160 0 0 {name=p_vss_2 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1510 -260 0 1 {name=p_dout_2 sig_type=std_logic lab=chain_2}
C {devices/lab_pin.sym} 1510 -220 0 1 {name=p_reg_2 sig_type=std_logic lab=reg[17:12]}
C {shift_reg_len6.sym} 1800 -260 0 0 {name=x4}
C {devices/lab_pin.sym} 1720 -330 0 0 {name=p_vdd_3 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 1720 -280 0 0 {name=p_clkb_3 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 1720 -260 0 0 {name=p_din_3 sig_type=std_logic lab=chain_2}
C {devices/lab_pin.sym} 1720 -240 0 0 {name=p_rst_3 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 1720 -220 0 0 {name=p_ena_3 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 1720 -160 0 0 {name=p_vss_3 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1880 -260 0 1 {name=p_dout_3 sig_type=std_logic lab=chain_3}
C {devices/lab_pin.sym} 1880 -220 0 1 {name=p_reg_3 sig_type=std_logic lab=reg[23:18]}
C {shift_reg_len6.sym} 2170 -260 0 0 {name=x5}
C {devices/lab_pin.sym} 2090 -330 0 0 {name=p_vdd_4 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 2090 -280 0 0 {name=p_clkb_4 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 2090 -260 0 0 {name=p_din_4 sig_type=std_logic lab=chain_3}
C {devices/lab_pin.sym} 2090 -240 0 0 {name=p_rst_4 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 2090 -220 0 0 {name=p_ena_4 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 2090 -160 0 0 {name=p_vss_4 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 2250 -260 0 1 {name=p_dout_4 sig_type=std_logic lab=chain_4}
C {devices/lab_pin.sym} 2250 -220 0 1 {name=p_reg_4 sig_type=std_logic lab=reg[29:24]}
C {shift_reg_len6.sym} 2540 -260 0 0 {name=x6}
C {devices/lab_pin.sym} 2460 -330 0 0 {name=p_vdd_5 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 2460 -280 0 0 {name=p_clkb_5 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 2460 -260 0 0 {name=p_din_5 sig_type=std_logic lab=chain_4}
C {devices/lab_pin.sym} 2460 -240 0 0 {name=p_rst_5 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 2460 -220 0 0 {name=p_ena_5 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 2460 -160 0 0 {name=p_vss_5 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 2620 -260 0 1 {name=p_dout_5 sig_type=std_logic lab=chain_5}
C {devices/lab_pin.sym} 2620 -220 0 1 {name=p_reg_5 sig_type=std_logic lab=reg[35:30]}
C {shift_reg_len6.sym} 690 80 0 0 {name=x7}
C {devices/lab_pin.sym} 610 10 0 0 {name=p_vdd_6 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 610 60 0 0 {name=p_clkb_6 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 610 80 0 0 {name=p_din_6 sig_type=std_logic lab=chain_5}
C {devices/lab_pin.sym} 610 100 0 0 {name=p_rst_6 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 610 120 0 0 {name=p_ena_6 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 610 180 0 0 {name=p_vss_6 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 770 80 0 1 {name=p_dout_6 sig_type=std_logic lab=chain_6}
C {devices/lab_pin.sym} 770 120 0 1 {name=p_reg_6 sig_type=std_logic lab=reg[41:36]}
C {shift_reg_len6.sym} 1060 80 0 0 {name=x8}
C {devices/lab_pin.sym} 980 10 0 0 {name=p_vdd_7 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 980 60 0 0 {name=p_clkb_7 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 980 80 0 0 {name=p_din_7 sig_type=std_logic lab=chain_6}
C {devices/lab_pin.sym} 980 100 0 0 {name=p_rst_7 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 980 120 0 0 {name=p_ena_7 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 980 180 0 0 {name=p_vss_7 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1140 80 0 1 {name=p_dout_7 sig_type=std_logic lab=chain_7}
C {devices/lab_pin.sym} 1140 120 0 1 {name=p_reg_7 sig_type=std_logic lab=reg[47:42]}
C {shift_reg_len6.sym} 1430 80 0 0 {name=x9}
C {devices/lab_pin.sym} 1350 10 0 0 {name=p_vdd_8 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 1350 60 0 0 {name=p_clkb_8 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 1350 80 0 0 {name=p_din_8 sig_type=std_logic lab=chain_7}
C {devices/lab_pin.sym} 1350 100 0 0 {name=p_rst_8 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 1350 120 0 0 {name=p_ena_8 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 1350 180 0 0 {name=p_vss_8 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1510 80 0 1 {name=p_dout_8 sig_type=std_logic lab=chain_8}
C {devices/lab_pin.sym} 1510 120 0 1 {name=p_reg_8 sig_type=std_logic lab=reg[53:48]}
C {shift_reg_len6.sym} 1800 80 0 0 {name=x10}
C {devices/lab_pin.sym} 1720 10 0 0 {name=p_vdd_9 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 1720 60 0 0 {name=p_clkb_9 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 1720 80 0 0 {name=p_din_9 sig_type=std_logic lab=chain_8}
C {devices/lab_pin.sym} 1720 100 0 0 {name=p_rst_9 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 1720 120 0 0 {name=p_ena_9 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 1720 180 0 0 {name=p_vss_9 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1880 80 0 1 {name=p_dout_9 sig_type=std_logic lab=chain_9}
C {devices/lab_pin.sym} 1880 120 0 1 {name=p_reg_9 sig_type=std_logic lab=reg[59:54]}
C {shift_reg_len6.sym} 2170 80 0 0 {name=x11}
C {devices/lab_pin.sym} 2090 10 0 0 {name=p_vdd_10 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 2090 60 0 0 {name=p_clkb_10 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 2090 80 0 0 {name=p_din_10 sig_type=std_logic lab=chain_9}
C {devices/lab_pin.sym} 2090 100 0 0 {name=p_rst_10 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 2090 120 0 0 {name=p_ena_10 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 2090 180 0 0 {name=p_vss_10 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 2250 80 0 1 {name=p_dout_10 sig_type=std_logic lab=chain_10}
C {devices/lab_pin.sym} 2250 120 0 1 {name=p_reg_10 sig_type=std_logic lab=reg[65:60]}
C {shift_reg_len6.sym} 2540 80 0 0 {name=x12}
C {devices/lab_pin.sym} 2460 10 0 0 {name=p_vdd_11 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 2460 60 0 0 {name=p_clkb_11 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 2460 80 0 0 {name=p_din_11 sig_type=std_logic lab=chain_10}
C {devices/lab_pin.sym} 2460 100 0 0 {name=p_rst_11 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 2460 120 0 0 {name=p_ena_11 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 2460 180 0 0 {name=p_vss_11 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 2620 80 0 1 {name=p_dout_11 sig_type=std_logic lab=chain_11}
C {devices/lab_pin.sym} 2620 120 0 1 {name=p_reg_11 sig_type=std_logic lab=reg[71:66]}
C {shift_reg_len6.sym} 690 420 0 0 {name=x13}
C {devices/lab_pin.sym} 610 350 0 0 {name=p_vdd_12 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 610 400 0 0 {name=p_clkb_12 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 610 420 0 0 {name=p_din_12 sig_type=std_logic lab=chain_11}
C {devices/lab_pin.sym} 610 440 0 0 {name=p_rst_12 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 610 460 0 0 {name=p_ena_12 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 610 520 0 0 {name=p_vss_12 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 770 420 0 1 {name=p_dout_12 sig_type=std_logic lab=chain_12}
C {devices/lab_pin.sym} 770 460 0 1 {name=p_reg_12 sig_type=std_logic lab=reg[77:72]}
C {shift_reg_len6.sym} 1060 420 0 0 {name=x14}
C {devices/lab_pin.sym} 980 350 0 0 {name=p_vdd_13 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 980 400 0 0 {name=p_clkb_13 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 980 420 0 0 {name=p_din_13 sig_type=std_logic lab=chain_12}
C {devices/lab_pin.sym} 980 440 0 0 {name=p_rst_13 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 980 460 0 0 {name=p_ena_13 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 980 520 0 0 {name=p_vss_13 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1140 420 0 1 {name=p_dout_13 sig_type=std_logic lab=chain_13}
C {devices/lab_pin.sym} 1140 460 0 1 {name=p_reg_13 sig_type=std_logic lab=reg[83:78]}
C {shift_reg_len6.sym} 1430 420 0 0 {name=x15}
C {devices/lab_pin.sym} 1350 350 0 0 {name=p_vdd_14 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 1350 400 0 0 {name=p_clkb_14 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 1350 420 0 0 {name=p_din_14 sig_type=std_logic lab=chain_13}
C {devices/lab_pin.sym} 1350 440 0 0 {name=p_rst_14 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 1350 460 0 0 {name=p_ena_14 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 1350 520 0 0 {name=p_vss_14 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1510 420 0 1 {name=p_dout_14 sig_type=std_logic lab=chain_14}
C {devices/lab_pin.sym} 1510 460 0 1 {name=p_reg_14 sig_type=std_logic lab=reg[89:84]}
C {shift_reg_len6.sym} 1800 420 0 0 {name=x16}
C {devices/lab_pin.sym} 1720 350 0 0 {name=p_vdd_15 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 1720 400 0 0 {name=p_clkb_15 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 1720 420 0 0 {name=p_din_15 sig_type=std_logic lab=chain_14}
C {devices/lab_pin.sym} 1720 440 0 0 {name=p_rst_15 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 1720 460 0 0 {name=p_ena_15 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 1720 520 0 0 {name=p_vss_15 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1880 420 0 1 {name=p_dout_15 sig_type=std_logic lab=chain_15}
C {devices/lab_pin.sym} 1880 460 0 1 {name=p_reg_15 sig_type=std_logic lab=reg[95:90]}
C {shift_reg_len6.sym} 2170 420 0 0 {name=x17}
C {devices/lab_pin.sym} 2090 350 0 0 {name=p_vdd_16 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 2090 400 0 0 {name=p_clkb_16 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 2090 420 0 0 {name=p_din_16 sig_type=std_logic lab=chain_15}
C {devices/lab_pin.sym} 2090 440 0 0 {name=p_rst_16 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 2090 460 0 0 {name=p_ena_16 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 2090 520 0 0 {name=p_vss_16 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 2250 420 0 1 {name=p_dout_16 sig_type=std_logic lab=chain_16}
C {devices/lab_pin.sym} 2250 460 0 1 {name=p_reg_16 sig_type=std_logic lab=reg[101:96]}
C {shift_reg_len6.sym} 2540 420 0 0 {name=x18}
C {devices/lab_pin.sym} 2460 350 0 0 {name=p_vdd_17 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 2460 400 0 0 {name=p_clkb_17 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 2460 420 0 0 {name=p_din_17 sig_type=std_logic lab=chain_16}
C {devices/lab_pin.sym} 2460 440 0 0 {name=p_rst_17 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 2460 460 0 0 {name=p_ena_17 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 2460 520 0 0 {name=p_vss_17 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 2620 420 0 1 {name=p_dout_17 sig_type=std_logic lab=chain_17}
C {devices/lab_pin.sym} 2620 460 0 1 {name=p_reg_17 sig_type=std_logic lab=reg[107:102]}
C {shift_reg_len6.sym} 690 760 0 0 {name=x19}
C {devices/lab_pin.sym} 610 690 0 0 {name=p_vdd_18 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 610 740 0 0 {name=p_clkb_18 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 610 760 0 0 {name=p_din_18 sig_type=std_logic lab=chain_17}
C {devices/lab_pin.sym} 610 780 0 0 {name=p_rst_18 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 610 800 0 0 {name=p_ena_18 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 610 860 0 0 {name=p_vss_18 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 770 760 0 1 {name=p_dout_18 sig_type=std_logic lab=chain_18}
C {devices/lab_pin.sym} 770 800 0 1 {name=p_reg_18 sig_type=std_logic lab=reg[113:108]}
C {shift_reg_len6.sym} 1060 760 0 0 {name=x20}
C {devices/lab_pin.sym} 980 690 0 0 {name=p_vdd_19 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 980 740 0 0 {name=p_clkb_19 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 980 760 0 0 {name=p_din_19 sig_type=std_logic lab=chain_18}
C {devices/lab_pin.sym} 980 780 0 0 {name=p_rst_19 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 980 800 0 0 {name=p_ena_19 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 980 860 0 0 {name=p_vss_19 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1140 760 0 1 {name=p_dout_19 sig_type=std_logic lab=chain_19}
C {devices/lab_pin.sym} 1140 800 0 1 {name=p_reg_19 sig_type=std_logic lab=reg[119:114]}
C {shift_reg_len6.sym} 1430 760 0 0 {name=x21}
C {devices/lab_pin.sym} 1350 690 0 0 {name=p_vdd_20 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 1350 740 0 0 {name=p_clkb_20 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 1350 760 0 0 {name=p_din_20 sig_type=std_logic lab=chain_19}
C {devices/lab_pin.sym} 1350 780 0 0 {name=p_rst_20 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 1350 800 0 0 {name=p_ena_20 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 1350 860 0 0 {name=p_vss_20 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1510 760 0 1 {name=p_dout_20 sig_type=std_logic lab=chain_20}
C {devices/lab_pin.sym} 1510 800 0 1 {name=p_reg_20 sig_type=std_logic lab=reg[125:120]}
C {shift_reg_len6.sym} 1800 760 0 0 {name=x22}
C {devices/lab_pin.sym} 1720 690 0 0 {name=p_vdd_21 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 1720 740 0 0 {name=p_clkb_21 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 1720 760 0 0 {name=p_din_21 sig_type=std_logic lab=chain_20}
C {devices/lab_pin.sym} 1720 780 0 0 {name=p_rst_21 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 1720 800 0 0 {name=p_ena_21 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 1720 860 0 0 {name=p_vss_21 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1880 760 0 1 {name=p_dout_21 sig_type=std_logic lab=chain_21}
C {devices/lab_pin.sym} 1880 800 0 1 {name=p_reg_21 sig_type=std_logic lab=reg[131:126]}
C {shift_reg_len6.sym} 2170 760 0 0 {name=x23}
C {devices/lab_pin.sym} 2090 690 0 0 {name=p_vdd_22 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 2090 740 0 0 {name=p_clkb_22 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 2090 760 0 0 {name=p_din_22 sig_type=std_logic lab=chain_21}
C {devices/lab_pin.sym} 2090 780 0 0 {name=p_rst_22 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 2090 800 0 0 {name=p_ena_22 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 2090 860 0 0 {name=p_vss_22 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 2250 760 0 1 {name=p_dout_22 sig_type=std_logic lab=chain_22}
C {devices/lab_pin.sym} 2250 800 0 1 {name=p_reg_22 sig_type=std_logic lab=reg[137:132]}
C {shift_reg_len6.sym} 2540 760 0 0 {name=x24}
C {devices/lab_pin.sym} 2460 690 0 0 {name=p_vdd_23 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 2460 740 0 0 {name=p_clkb_23 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 2460 760 0 0 {name=p_din_23 sig_type=std_logic lab=chain_22}
C {devices/lab_pin.sym} 2460 780 0 0 {name=p_rst_23 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 2460 800 0 0 {name=p_ena_23 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 2460 860 0 0 {name=p_vss_23 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 2620 760 0 1 {name=p_dout_23 sig_type=std_logic lab=chain_23}
C {devices/lab_pin.sym} 2620 800 0 1 {name=p_reg_23 sig_type=std_logic lab=reg[143:138]}
C {shift_reg_len6.sym} 690 1100 0 0 {name=x25}
C {devices/lab_pin.sym} 610 1030 0 0 {name=p_vdd_24 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 610 1080 0 0 {name=p_clkb_24 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 610 1100 0 0 {name=p_din_24 sig_type=std_logic lab=chain_23}
C {devices/lab_pin.sym} 610 1120 0 0 {name=p_rst_24 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 610 1140 0 0 {name=p_ena_24 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 610 1200 0 0 {name=p_vss_24 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 770 1100 0 1 {name=p_dout_24 sig_type=std_logic lab=chain_24}
C {devices/lab_pin.sym} 770 1140 0 1 {name=p_reg_24 sig_type=std_logic lab=reg[149:144]}
C {shift_reg_len6.sym} 1060 1100 0 0 {name=x26}
C {devices/lab_pin.sym} 980 1030 0 0 {name=p_vdd_25 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 980 1080 0 0 {name=p_clkb_25 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 980 1100 0 0 {name=p_din_25 sig_type=std_logic lab=chain_24}
C {devices/lab_pin.sym} 980 1120 0 0 {name=p_rst_25 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 980 1140 0 0 {name=p_ena_25 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 980 1200 0 0 {name=p_vss_25 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1140 1100 0 1 {name=p_dout_25 sig_type=std_logic lab=chain_25}
C {devices/lab_pin.sym} 1140 1140 0 1 {name=p_reg_25 sig_type=std_logic lab=reg[155:150]}
C {shift_reg_len6.sym} 1430 1100 0 0 {name=x27}
C {devices/lab_pin.sym} 1350 1030 0 0 {name=p_vdd_26 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 1350 1080 0 0 {name=p_clkb_26 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 1350 1100 0 0 {name=p_din_26 sig_type=std_logic lab=chain_25}
C {devices/lab_pin.sym} 1350 1120 0 0 {name=p_rst_26 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 1350 1140 0 0 {name=p_ena_26 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 1350 1200 0 0 {name=p_vss_26 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1510 1100 0 1 {name=p_dout_26 sig_type=std_logic lab=chain_26}
C {devices/lab_pin.sym} 1510 1140 0 1 {name=p_reg_26 sig_type=std_logic lab=reg[161:156]}
C {shift_reg_len6.sym} 1800 1100 0 0 {name=x28}
C {devices/lab_pin.sym} 1720 1030 0 0 {name=p_vdd_27 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 1720 1080 0 0 {name=p_clkb_27 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 1720 1100 0 0 {name=p_din_27 sig_type=std_logic lab=chain_26}
C {devices/lab_pin.sym} 1720 1120 0 0 {name=p_rst_27 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 1720 1140 0 0 {name=p_ena_27 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 1720 1200 0 0 {name=p_vss_27 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1880 1100 0 1 {name=p_dout_27 sig_type=std_logic lab=chain_27}
C {devices/lab_pin.sym} 1880 1140 0 1 {name=p_reg_27 sig_type=std_logic lab=reg[167:162]}
C {shift_reg_len6.sym} 2170 1100 0 0 {name=x29}
C {devices/lab_pin.sym} 2090 1030 0 0 {name=p_vdd_28 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 2090 1080 0 0 {name=p_clkb_28 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 2090 1100 0 0 {name=p_din_28 sig_type=std_logic lab=chain_27}
C {devices/lab_pin.sym} 2090 1120 0 0 {name=p_rst_28 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 2090 1140 0 0 {name=p_ena_28 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 2090 1200 0 0 {name=p_vss_28 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 2250 1100 0 1 {name=p_dout_28 sig_type=std_logic lab=chain_28}
C {devices/lab_pin.sym} 2250 1140 0 1 {name=p_reg_28 sig_type=std_logic lab=reg[173:168]}
C {shift_reg_len6.sym} 2540 1100 0 0 {name=x30}
C {devices/lab_pin.sym} 2460 1030 0 0 {name=p_vdd_29 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 2460 1080 0 0 {name=p_clkb_29 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 2460 1100 0 0 {name=p_din_29 sig_type=std_logic lab=chain_28}
C {devices/lab_pin.sym} 2460 1120 0 0 {name=p_rst_29 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 2460 1140 0 0 {name=p_ena_29 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 2460 1200 0 0 {name=p_vss_29 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 2620 1100 0 1 {name=p_dout_29 sig_type=std_logic lab=chain_29}
C {devices/lab_pin.sym} 2620 1140 0 1 {name=p_reg_29 sig_type=std_logic lab=reg[179:174]}
C {shift_reg_len6.sym} 690 1440 0 0 {name=x31}
C {devices/lab_pin.sym} 610 1370 0 0 {name=p_vdd_30 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 610 1420 0 0 {name=p_clkb_30 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 610 1440 0 0 {name=p_din_30 sig_type=std_logic lab=chain_29}
C {devices/lab_pin.sym} 610 1460 0 0 {name=p_rst_30 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 610 1480 0 0 {name=p_ena_30 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 610 1540 0 0 {name=p_vss_30 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 770 1440 0 1 {name=p_dout_30 sig_type=std_logic lab=chain_30}
C {devices/lab_pin.sym} 770 1480 0 1 {name=p_reg_30 sig_type=std_logic lab=reg[185:180]}
C {shift_reg_len6.sym} 1060 1440 0 0 {name=x32}
C {devices/lab_pin.sym} 980 1370 0 0 {name=p_vdd_31 sig_type=std_logic lab=VPWR}
C {devices/lab_pin.sym} 980 1420 0 0 {name=p_clkb_31 sig_type=std_logic lab=clkb}
C {devices/lab_pin.sym} 980 1440 0 0 {name=p_din_31 sig_type=std_logic lab=chain_30}
C {devices/lab_pin.sym} 980 1460 0 0 {name=p_rst_31 sig_type=std_logic lab=rstb}
C {devices/lab_pin.sym} 980 1480 0 0 {name=p_ena_31 sig_type=std_logic lab=ena}
C {devices/lab_pin.sym} 980 1540 0 0 {name=p_vss_31 sig_type=std_logic lab=VGND}
C {devices/lab_pin.sym} 1140 1440 0 1 {name=p_dout_31 sig_type=std_logic lab=out}
C {devices/lab_pin.sym} 1140 1480 0 1 {name=p_reg_31 sig_type=std_logic lab=reg[191:186]}
