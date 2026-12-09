module mux_16 (
    input  logic [15:0] a,
    input  logic [15:0] b,
    input  logic        sel,
    output logic [15:0] out
);

    for (genvar i = 0; i < 16; i = i + 1) begin : gen_mux
        mux_n2t
          mux_gate (
            .a   (a[i]),
            .b   (b[i]),
            .sel (sel),
            .out (out[i])
        );
    end

endmodule
