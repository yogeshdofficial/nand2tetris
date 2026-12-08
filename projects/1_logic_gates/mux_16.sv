module mux_16 (
    input  logic [15:0] a,
    input  logic [15:0] b,
    input  logic        sel,
    output logic [15:0] out
);

    generate
        genvar i;
        for (i = 0; i < 16; i = i + 1) begin
            mux_n2t
              mux_n2t (
                .a   (a[i]),
                .b   (b[i]),
                .sel (sel),
                .out (out[i])
            );
        end
    endgenerate

endmodule
