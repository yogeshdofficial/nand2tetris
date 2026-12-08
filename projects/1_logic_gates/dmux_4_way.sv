module dmux_4_way (
    input  logic       in,
    input  logic [1:0] sel,
    output logic       a,
    output logic       b,
    output logic       c,
    output logic       d


);

    logic ab;
    logic cd;

    dmux_n2t
      in_dmux_ab_cd (
        .in  (in),
        .sel (sel[1]),
        .a   (ab),
        .b   (cd)
    );

    dmux_n2t
      ab_dmux_a_b (
        .in  (ab),
        .sel (sel[0]),

        .a   (a),
        .b   (b)

    );
    dmux_n2t
      cd_dmux_c_d (
        .in  (cd),
        .sel (sel[0]),
        .a   (c),
        .b   (d)
    );




endmodule
