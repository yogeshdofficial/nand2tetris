module mux_4_way_16 (
    input  logic [15:0] a,
    input  logic [15:0] b,
    input  logic [15:0] c,
    input  logic [15:0] d,
    input  logic [1:0]  sel,
    output logic [15:0] out
);

    logic [15:0] a_mux_b;
    logic [15:0] c_mux_d;

    mux_16
      a_mux_b_gate (
        .a   (a),
        .b   (b),
        .sel (sel[0]),
        .out (a_mux_b)
    );

    mux_16
      c_mux_d_gate (
        .a   (c),
        .b   (d),
        .sel (sel[0]),
        .out (c_mux_d)
    );

    mux_16
      final_mux (
        .a   (a_mux_b),
        .b   (c_mux_d),
        .sel (sel[1]),
        .out (out)
    );


endmodule
