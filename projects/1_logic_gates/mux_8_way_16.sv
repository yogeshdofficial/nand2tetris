module mux_8_way_16 (
    input  logic [15:0] a,
    input  logic [15:0] b,
    input  logic [15:0] c,
    input  logic [15:0] d,
    input  logic [15:0] e,
    input  logic [15:0] f,
    input  logic [15:0] g,
    input  logic [15:0] h,
    input  logic [2:0]  sel,
    output logic [15:0] out
);

    logic [15:0] mux_abcd;
    logic [15:0] mux_efgh;


    mux_4_way_16
      mux_abcd_gate (
        .a   (a),
        .b   (b),
        .c   (c),
        .d   (d),
        .sel (sel[1:0]),
        .out (mux_abcd)
    );

    mux_4_way_16
      mux_efgh_gate (
        .a   (e),
        .b   (f),
        .c   (g),
        .d   (h),
        .sel (sel[1:0]),
        .out (mux_efgh)
    );
    mux_16
      final_mux_gate (
        .a   (mux_abcd),
        .b   (mux_efgh),
        .sel (sel[2]),
        .out (out)
    );


endmodule
