module dmux_8_way (
    input  logic       in,
    input  logic [2:0] sel,
    output logic       a,
    output logic       b,
    output logic       c,
    output logic       d,
    output logic       e,
    output logic       f,
    output logic       g,
    output logic       h


);


    logic abcd;
    logic efgh;

    dmux_n2t
      abcd_dmux_efgh_gate (
        .in  (in),
        .sel (sel[2]),
        .a   (abcd),
        .b   (efgh)
    );


    dmux_4_way
      abcd_dmux_gate (
        .in  (abcd),
        .sel (sel[1:0]),
        .a   (a),
        .b   (b),
        .c   (c),
        .d   (d)
    );

    dmux_4_way
      efgh_dmux_gate (
        .in  (efgh),
        .sel (sel[1:0]),
        .a   (e),
        .b   (f),
        .c   (g),
        .d   (h)
    );


endmodule
