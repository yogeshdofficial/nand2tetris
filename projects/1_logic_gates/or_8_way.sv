module or_8_way (
    input  logic [7:0] in,
    output logic       out
);

    logic or_0_1;
    logic or_2_3;
    logic or_4_5;
    logic or_6_7;

    logic or_0_1_2_3;
    logic or_4_5_6_7;

    or_n2t
      or_0_1_gate (
        .a   (in[0]),
        .b   (in[1]),
        .out (or_0_1)
    );
    or_n2t
      or_2_3_gate (
        .a   (in[2]),
        .b   (in[3]),
        .out (or_2_3)
    );
    or_n2t
      or_4_5_gate (
        .a   (in[4]),
        .b   (in[5]),
        .out (or_4_5)
    );
    or_n2t
      or_6_7_gate (
        .a   (in[6]),
        .b   (in[7]),
        .out (or_6_7)
    );
    ;
    or_n2t
      or_0_1_2_3_gate (
        .a   (or_0_1),
        .b   (or_2_3),
        .out (or_0_1_2_3)
    );
    or_n2t
      or_4_5_6_7_gate (
        .a   (or_4_5),
        .b   (or_6_7),
        .out (or_4_5_6_7)
    );

    or_n2t
      or_final_gate (
        .a   (or_0_1_2_3),
        .b   (or_4_5_6_7),
        .out (out)
    );


endmodule
